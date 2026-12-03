#!/usr/bin/env python3
"""
md2pdf.py - Convert a Markdown file to PDF, bundling everything it references.

What "attachments included" means here:
  * Local images  (![alt](pics/chart.png))  -> embedded directly into the page.
  * Local files   ([data](data/sales.csv))  -> embedded in the PDF as real file
                                               attachments (the paperclip panel
                                               in Acrobat / Preview / Chrome),
                                               and listed in an "Attachments"
                                               section at the end of the document.
  * Local PDFs    ([report](report.pdf))    -> same as above, or with
                                               --append-pdfs their pages are
                                               merged onto the end of the output.
  * Web URLs and #anchors are left alone.

Math (LaTeX) is typeset too:  $x^2$   $$\\int_0^1 f\\,dx$$   \\(x\\)   \\[x\\]
  Each formula becomes a vector (SVG) image drawn with matplotlib's built-in
  LaTeX engine, so no TeX installation is needed. Matrices (matrix, pmatrix,
  bmatrix, Bmatrix, vmatrix, Vmatrix), cases and aligned/align/gather blocks are
  supported. Code blocks and `inline code` are never touched, and currency like
  "$5 and $10" is left alone. Anything that can't be typeset is shown as plain
  TeX and reported on stderr.

Install:
    pip install markdown pypdf weasyprint matplotlib

    WeasyPrint needs the Pango library on some systems (see
    https://doc.courtbouillon.org/weasyprint/stable/first_steps.html).
    If WeasyPrint can't be imported, the script falls back to `wkhtmltopdf`
    when it is on your PATH.

Usage:
    python md2pdf.py notes.md
    python md2pdf.py notes.md -o out/notes.pdf
    python md2pdf.py notes.md --append-pdfs
    python md2pdf.py notes.md --no-attach
    python md2pdf.py notes.md --no-math      # leave $...$ untouched
"""

import argparse
import base64
import html as html_lib
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
from io import BytesIO
from pathlib import Path
from urllib.parse import unquote, urlparse

import markdown
from pypdf import PdfReader, PdfWriter

try:
    from weasyprint import HTML as WeasyHTML
except (ImportError, OSError):  # OSError = Pango/GLib missing on this machine
    WeasyHTML = None


CSS = """
@page { size: A4; margin: 2cm 1.8cm; }
body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
       font-size: 11pt; line-height: 1.5; color: #1a1a1a; }
h1, h2, h3, h4 { line-height: 1.25; margin: 1.4em 0 0.5em; page-break-after: avoid; }
h1 { font-size: 22pt; border-bottom: 1px solid #ccc; padding-bottom: 0.2em; }
h2 { font-size: 17pt; border-bottom: 1px solid #e3e3e3; padding-bottom: 0.15em; }
h3 { font-size: 14pt; }
p, li { orphans: 3; widows: 3; }
a { color: #0b5fb0; text-decoration: none; }
img { max-width: 100%; height: auto; }
code { font-family: Menlo, Consolas, "Courier New", monospace; font-size: 9.5pt;
       background: #f3f3f3; padding: 0.1em 0.3em; border-radius: 3px; }
pre { background: #f6f6f6; border: 1px solid #e1e1e1; border-radius: 4px;
      padding: 0.7em 0.9em; white-space: pre-wrap; word-wrap: break-word;
      page-break-inside: avoid; }
pre code { background: none; padding: 0; }
blockquote { margin: 1em 0; padding: 0.1em 1em; color: #555; border-left: 4px solid #ddd; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; }
th, td { border: 1px solid #d0d0d0; padding: 0.4em 0.6em; text-align: left; vertical-align: top; }
th { background: #f0f0f0; }
tr { page-break-inside: avoid; }
hr { border: 0; border-top: 1px solid #ddd; margin: 1.5em 0; }
.math-display { display: block; text-align: center; margin: 0.8em 0; }
.math-line { display: block; margin: 0.3em 0; }
img.math { max-width: 100%; }
code.math-fallback { color: #a40000; background: #fdf1f1; }
.attachments { margin-top: 2.5em; padding-top: 0.5em; border-top: 2px solid #ccc; }
.attachments li { margin: 0.2em 0; }
.attachments .src { color: #777; font-size: 9pt; }
"""

IMG_RE = re.compile(r'(<img\b[^>]*?\bsrc=")([^"]+)(")', re.IGNORECASE)
A_RE = re.compile(r'<a\b([^>]*?)\bhref="([^"]*)"([^>]*)>(.*?)</a>', re.IGNORECASE | re.DOTALL)


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def local_path(ref: str, base_dir: Path):
    """Return a resolved Path if `ref` points at a local file, else None."""
    ref = ref.strip()
    if not ref or ref.startswith("#"):
        return None
    parsed = urlparse(ref)
    if parsed.scheme and len(parsed.scheme) > 1 and parsed.scheme != "file":
        return None  # http:, https:, mailto:, data:, ...  (len>1 skips "C:" drives)
    raw = parsed.path if parsed.scheme == "file" else ref.split("#", 1)[0].split("?", 1)[0]
    raw = unquote(raw)
    if not raw:
        return None
    p = Path(raw)
    return (p if p.is_absolute() else base_dir / p).resolve()


def to_data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def human_size(n: int) -> str:
    return f"{n} bytes" if n < 1024 else f"{n / 1024:.1f} KB"


def unique_name(name: str, used: set) -> str:
    """Avoid two attachments with the same filename."""
    if name not in used:
        return name
    stem, suffix = Path(name).stem, Path(name).suffix
    i = 2
    while f"{stem}_{i}{suffix}" in used:
        i += 1
    return f"{stem}_{i}{suffix}"


# --------------------------------------------------------------------------- #
# Math:  $..$  $$..$$  \(..\)  \[..\]   ->   inline SVG images
# --------------------------------------------------------------------------- #
# WeasyPrint and wkhtmltopdf can't run MathJax/KaTeX (no JavaScript), so every
# formula is typeset with matplotlib's built-in LaTeX engine ("mathtext") and
# embedded as a vector image. Matrices, cases and aligned blocks, which mathtext
# can't do by itself, are laid out here from individually typeset cells.

INLINE_PT, DISPLAY_PT = 11.0, 12.5   # font size of inline / display formulas
_PAD = 1.5                           # pt of padding so italics aren't clipped
_PREC = 10                           # measure at 10x resolution for accuracy


class MathError(Exception):
    pass


_mpl = None


def _mpl_modules():
    """Import matplotlib lazily (only documents that contain math need it)."""
    global _mpl
    if _mpl is None:
        from matplotlib import rcParams
        from matplotlib.figure import Figure
        from matplotlib.font_manager import FontProperties
        from matplotlib.mathtext import MathTextParser
        from matplotlib.patches import PathPatch
        from matplotlib.path import Path as MPath

        rcParams["mathtext.fontset"] = "cm"     # Computer Modern, like LaTeX
        rcParams["svg.fonttype"] = "path"       # glyphs as outlines: no font needed
        _mpl = dict(Figure=Figure, FP=FontProperties, PathPatch=PathPatch,
                    Path=MPath, parser=MathTextParser("path"))
    return _mpl


class _Text:
    """One run of ordinary math, typeset by mathtext."""

    def __init__(self, tex, fs):
        self.tex, self.fs = tex.strip(), fs
        self.w = self.a = self.d = 0.0          # width, ascent, descent (pt)
        if not self.tex:
            return
        m = _mpl_modules()
        try:
            w, h, d = m["parser"].parse(f"${self.tex}$", 72 * _PREC, m["FP"](size=fs))[:3]
        except Exception as exc:
            msg = next((l for l in str(exc).splitlines() if l.strip()), "cannot parse")
            raise MathError(msg.strip()) from None
        self.w, self.a, self.d = w / _PREC, (h - d) / _PREC, d / _PREC

    def draw(self, ax, x, y):
        if self.tex:
            ax.text(x, y, f"${self.tex}$", fontsize=self.fs, ha="left", va="baseline")


_BRACKETS = {  # environment -> (left, right)
    "matrix": (None, None), "pmatrix": ("paren", "paren"), "bmatrix": ("square", "square"),
    "Bmatrix": ("brace", "brace"), "vmatrix": ("bar", "bar"), "Vmatrix": ("dbar", "dbar"),
    "cases": ("brace", None),
}


class _Matrix:
    """matrix / pmatrix / bmatrix / ... / cases, drawn from typeset cells."""

    def __init__(self, kind, rows, fs):
        self.fs = fs
        self.left, self.right = _BRACKETS[kind]
        self.center_cells = kind != "cases"
        cells = [[_Text(c, fs) for c in r] for r in rows]
        ncols = max(len(r) for r in cells)
        for r in cells:
            r.extend(_Text("", fs) for _ in range(ncols - len(r)))
        self.cells = cells
        self.colw = [max(r[j].w for r in cells) for j in range(ncols)]
        self.row_a = [max(0.7 * fs, max(c.a for c in r)) for r in cells]
        self.row_d = [max(0.25 * fs, max(c.d for c in r)) for r in cells]
        self.colsep, self.rowsep = 0.9 * fs, 0.3 * fs
        self.bw, gap = 0.4 * fs, 0.3 * fs
        self.total = sum(a + d for a, d in zip(self.row_a, self.row_d)) + self.rowsep * (len(cells) - 1)
        self.axis = 0.25 * fs                      # centre the block on the math axis
        self.a = self.total / 2 + self.axis
        self.d = max(0.0, self.total / 2 - self.axis)
        self.lw = self.bw + gap if self.left else 0.0
        self.rw = self.bw + gap if self.right else 0.0
        self.w = self.lw + sum(self.colw) + self.colsep * (ncols - 1) + self.rw

    def draw(self, ax, x, y):
        top, bot = y + self.a, y - self.d
        if self.left:
            self._bracket(ax, self.left, x, x + self.bw, top, bot)
        if self.right:
            self._bracket(ax, self.right, x + self.w, x + self.w - self.bw, top, bot)
        col_x, cx = [], x + self.lw
        for w in self.colw:
            col_x.append(cx)
            cx += w + self.colsep
        cursor = top
        for i, row in enumerate(self.cells):
            base = cursor - self.row_a[i]
            for j, cell in enumerate(row):
                off = (self.colw[j] - cell.w) / 2 if self.center_cells else 0.0
                cell.draw(ax, col_x[j] + off, base)
            cursor -= self.row_a[i] + self.row_d[i] + self.rowsep

    def _bracket(self, ax, kind, xo, xi, top, bot):
        """xo = outer edge, xi = edge nearest the content (works for both sides)."""
        m = _mpl_modules()
        P = m["Path"]
        mid, xm = (top + bot) / 2, (xo + xi) / 2
        if kind == "paren":
            v = [(xi, top), (2 * xo - xi, mid), (xi, bot)]
            c = [P.MOVETO, P.CURVE3, P.CURVE3]
        elif kind == "square":
            v = [(xi, top), (xo, top), (xo, bot), (xi, bot)]
            c = [P.MOVETO, P.LINETO, P.LINETO, P.LINETO]
        elif kind in ("bar", "dbar"):
            xs = [xo] if kind == "bar" else [xo, xo + (xi - xo) * 0.55]
            v = [pt for x_ in xs for pt in ((x_, top), (x_, bot))]
            c = [P.MOVETO, P.LINETO] * len(xs)
        else:  # brace
            r = min(0.55 * self.fs, (top - bot) / 4)
            v = [(xi, top), (xm, top), (xm, top - r), (xm, mid + r), (xm, mid), (xo, mid),
                 (xm, mid), (xm, mid - r), (xm, bot + r), (xm, bot), (xi, bot)]
            c = [P.MOVETO, P.CURVE3, P.CURVE3, P.LINETO, P.CURVE3, P.CURVE3,
                 P.CURVE3, P.CURVE3, P.LINETO, P.CURVE3, P.CURVE3]
        ax.add_patch(m["PathPatch"](P(v, c), fill=False, ec="black", lw=0.7, capstyle="round"))


_MATRIX_RE = re.compile(r"\\begin\{(matrix|pmatrix|bmatrix|Bmatrix|vmatrix|Vmatrix|cases)\}(.*?)\\end\{\1\}", re.S)
_ROWS_ENV_RE = re.compile(
    r"\\begin\{(aligned|alignedat|align\*?|flalign\*?|gather\*?|gathered|split|eqnarray\*?|"
    r"multline\*?|equation\*?)\}(?:\{\d+\})?(.*)\\end\{\1\}", re.S)
_AMP_RE = re.compile(r"(?<!\\)&")


def _split_rows(body):
    """Split on \\ but only at nesting depth 0 (not inside a matrix)."""
    rows, depth, last = [], 0, 0
    for m in re.finditer(r"\\begin\{|\\end\{|\\\\", body):
        if m.group(0) == "\\begin{":
            depth += 1
        elif m.group(0) == "\\end{":
            depth -= 1
        elif depth == 0:
            rows.append(body[last:m.start()])
            last = m.end()
    rows.append(body[last:])
    return [r.strip() for r in rows if r.strip()]


def _normalize(tex):
    tex = " ".join(tex.split())
    tex = re.sub(r"\\(?:display|text|script)style(?![A-Za-z])", "", tex)
    tex = re.sub(r"\\[dt]frac(?![A-Za-z])", r"\\frac", tex)
    tex = re.sub(r"\\label\{[^}]*\}|\\tag\*?\{[^}]*\}|\\nonumber|\\notag", "", tex)
    tex = re.sub(r"\\(?:big|Big|bigg|Bigg)[lrm]?(?![A-Za-z])", "", tex)
    tex = re.sub(r"\\operatorname\*", r"\\operatorname", tex)
    tex = re.sub(r"\\textbf\{", r"\\mathbf{", tex)
    tex = re.sub(r"\\l(vert|Vert)(?![A-Za-z])", lambda m: "|" if m.group(1) == "vert" else r"\|", tex)
    tex = re.sub(r"\\r(vert|Vert)(?![A-Za-z])", lambda m: "|" if m.group(1) == "vert" else r"\|", tex)
    for short, long_ in (("le", "leq"), ("ge", "geq"), ("ne", "neq")):
        tex = re.sub(rf"\\{short}(?![A-Za-z])", rf"\\{long_}", tex)
    return tex.strip()


def _line_boxes(tex, fs, in_rows=False):
    boxes, pos = [], 0

    def text_box(chunk):
        if in_rows:
            chunk = _AMP_RE.sub(" ", chunk)
        if re.search(r"\\(?:begin|end)\{", chunk):
            name = re.search(r"\\(?:begin|end)\{([^}]*)\}", chunk).group(1)
            raise MathError(f"unsupported environment '{name}'")
        return _Text(chunk, fs) if chunk.strip() else None

    for m in _MATRIX_RE.finditer(tex):
        b = text_box(tex[pos:m.start()])
        if b:
            boxes.append(b)
        body = m.group(2)
        if re.search(r"\\begin\{", body):
            raise MathError("nested environments are not supported")
        rows = [_AMP_RE.split(r) for r in _split_rows(body)]
        rows = [[c.strip() for c in r] for r in rows]
        if not rows:
            raise MathError("empty matrix")
        boxes.append(_Matrix(m.group(1), rows, fs))
        pos = m.end()
    b = text_box(tex[pos:])
    if b:
        boxes.append(b)
    if not boxes:
        raise MathError("empty formula")
    return boxes


def _compose(boxes, fs):
    """Lay boxes out left-to-right on a shared baseline -> (svg, width, height, descent)."""
    m = _mpl_modules()
    gap, xs, x = 0.25 * fs, [], _PAD
    for i, b in enumerate(boxes):
        if i and (isinstance(b, _Matrix) or isinstance(boxes[i - 1], _Matrix)):
            x += gap
        xs.append(x)
        x += b.w
    W = x + _PAD
    desc = max(b.d for b in boxes) + _PAD
    H = max(b.a for b in boxes) + _PAD + desc
    fig = m["Figure"](figsize=(W / 72, H / 72))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    for b, x0 in zip(boxes, xs):
        b.draw(ax, x0, desc)
    buf = BytesIO()
    fig.savefig(buf, format="svg", transparent=True)
    return buf.getvalue(), W, H, desc


def math_to_html(tex, display):
    """LaTeX -> HTML (inline <img>s). Raises MathError if it can't be typeset."""
    fs = DISPLAY_PT if display else INLINE_PT
    tex = _normalize(tex)
    rows = _ROWS_ENV_RE.fullmatch(tex)
    lines = _split_rows(rows.group(2)) if rows else [tex]
    imgs = []
    for line in lines:
        svg, W, _H, desc = _compose(_line_boxes(line, fs, in_rows=bool(rows)), fs)
        uri = "data:image/svg+xml;base64," + base64.b64encode(svg).decode("ascii")
        imgs.append(
            f'<img class="math" alt="{html_lib.escape(line, quote=True)}" src="{uri}" '
            f'style="width:{W:.2f}pt;vertical-align:-{desc:.2f}pt">'
        )
    if display:
        return '<span class="math-display">' + "".join(
            f'<span class="math-line">{i}</span>' for i in imgs) + "</span>"
    return "<br>".join(imgs)


# ---- finding the math in the Markdown source ------------------------------ #
_CODE_RE = re.compile(
    r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$|``[^\n]+?``|`[^`\n]+`", re.M | re.S)
_DISPLAY_RES = [re.compile(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", re.S), re.compile(r"\\\[(.+?)\\\]", re.S)]
_INLINE_RES = [
    re.compile(r"\\\((.+?)\\\)", re.S),
    # Pandoc rules: opening $ is followed by a non-space, closing $ is preceded by a
    # non-space and NOT followed by a digit -> "costs $5 and $10" stays text.
    re.compile(r"(?<![\\$])\$(?=[^\s$])((?:\\.|[^$\n\\])+?)(?<![\s\\])\$(?![\d$])"),
]


def extract_math(text):
    """Swap every formula for a harmless token so Markdown can't mangle it."""
    store = []

    def stash(display):
        def _f(m):
            store.append((m.group(1), display, m.group(0)))
            return f"zqmath{len(store) - 1}qz"
        return _f

    def convert(chunk):
        for rx in _DISPLAY_RES:
            chunk = rx.sub(stash(True), chunk)
        for rx in _INLINE_RES:
            chunk = rx.sub(stash(False), chunk)
        return chunk.replace("\\$", "&#36;")   # \$ -> literal dollar sign

    out, pos = [], 0
    for m in _CODE_RE.finditer(text):           # skip code blocks / code spans
        out += [convert(text[pos:m.start()]), m.group(0)]
        pos = m.end()
    out.append(convert(text[pos:]))
    return "".join(out), store


def restore_math(body, store):
    cache, warned, state = {}, set(), {"ok": True}

    def fallback(raw):
        return f'<code class="math-fallback">{html_lib.escape(raw)}</code>'

    def rep(m):
        tex, display, raw = store[int(m.group(1))]
        if not state["ok"]:
            return fallback(raw)
        key = (tex, display)
        if key not in cache:
            try:
                cache[key] = math_to_html(tex, display)
            except ImportError:
                state["ok"] = False
                print("  [warn] math found but matplotlib is not installed "
                      "(pip install matplotlib); showing raw TeX", file=sys.stderr)
                return fallback(raw)
            except MathError as exc:
                if key not in warned:
                    warned.add(key)
                    snippet = " ".join(tex.split())
                    print(f"  [warn] could not typeset math ({exc}): "
                          f"{snippet[:70]}{'...' if len(snippet) > 70 else ''}", file=sys.stderr)
                cache[key] = fallback(raw)
        return cache[key]

    # Only swap tokens in text, never inside a tag: the TOC extension copies heading
    # text into id="..." (drop the token there), alt/title attributes get the raw TeX.
    body = re.sub(r'\bid="[^"]*"', lambda m: re.sub(r"-?zqmath\d+qz", "", m.group(0)), body)
    parts = re.split(r"(<[^>]*>)", body)
    for i, part in enumerate(parts):
        if "zqmath" not in part:
            continue
        if i % 2:   # a tag
            parts[i] = re.sub(r"zqmath(\d+)qz",
                              lambda m: html_lib.escape(store[int(m.group(1))][2], quote=True), part)
        else:       # text between tags
            parts[i] = re.sub(r"zqmath(\d+)qz", rep, part)
    return "".join(parts)


# --------------------------------------------------------------------------- #
# Markdown -> HTML (inlining images, collecting attachments)
# --------------------------------------------------------------------------- #
def build_html(md_path: Path, attach: bool, append_pdfs: bool = False, math: bool = True):
    base_dir = md_path.parent
    text = md_path.read_text(encoding="utf-8")
    math_store = []
    if math:
        text, math_store = extract_math(text)

    body = markdown.markdown(
        text,
        extensions=["extra", "sane_lists", "toc", "nl2br"],
        output_format="html5",
    )

    # 1) Embed local images as data URIs so they always render.
    def embed_img(m):
        path = local_path(m.group(2), base_dir)
        if path is None:
            return m.group(0)
        if not path.is_file():
            print(f"  [warn] image not found, left as-is: {m.group(2)}", file=sys.stderr)
            return m.group(0)
        return f"{m.group(1)}{to_data_uri(path)}{m.group(3)}"

    body = IMG_RE.sub(embed_img, body)

    # 2) Collect links to local files (skip links that wrap an <img>; those are images).
    attachments = {}  # resolved Path -> {"name": str, "label": str, "ref": str}
    used_names = set()

    def handle_link(m):
        pre, href, post, inner = m.group(1), m.group(2), m.group(3), m.group(4)
        path = local_path(href, base_dir)
        if path is None:
            return m.group(0)
        if not path.is_file():
            print(f"  [warn] linked file not found, left as plain text: {href}", file=sys.stderr)
            return inner  # drop the dead link, keep the text
        if attach and path not in attachments:
            name = unique_name(path.name, used_names)
            used_names.add(name)
            label = re.sub(r"<[^>]+>", "", inner).strip() or path.name
            mode = "appended" if append_pdfs and path.suffix.lower() == ".pdf" else "attached"
            attachments[path] = {"name": name, "label": label, "mode": mode}
        # A file path means nothing inside a PDF, so turn the link into plain text + a marker.
        return f"{inner} <small>({attachments[path]['mode']})</small>" if attach else inner

    body = A_RE.sub(handle_link, body)

    # 3) Appendix listing what was attached.
    if attachments:
        items = "".join(
            f'<li>{html_lib.escape(info["label"])} &mdash; <code>{html_lib.escape(info["name"])}</code>'
            f' <span class="src">({info["mode"]}, {human_size(p.stat().st_size)})</span></li>'
            for p, info in attachments.items()
        )
        body += (
            '<div class="attachments"><h2>Attachments</h2>'
            "<p>Files marked &ldquo;attached&rdquo; are embedded in this PDF: open your "
            "viewer&rsquo;s attachments panel (paperclip icon) to save them. "
            "Files marked &ldquo;appended&rdquo; are included as pages at the end.</p>"
            f"<ul>{items}</ul></div>"
        )

    if math_store:
        body = restore_math(body, math_store)

    title_match = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.IGNORECASE | re.DOTALL)
    title = re.sub(r"<[^>]+>", "", title_match.group(1)).strip() if title_match else md_path.stem

    html_doc = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<title>{html_lib.escape(title)}</title><style>{CSS}</style></head>"
        f"<body>{body}</body></html>"
    )
    return html_doc, title, attachments


# --------------------------------------------------------------------------- #
# HTML -> PDF bytes
# --------------------------------------------------------------------------- #
def html_to_pdf(html_doc: str, base_dir: Path) -> bytes:
    if WeasyHTML is not None:
        return WeasyHTML(string=html_doc, base_url=str(base_dir)).write_pdf()

    wk = shutil.which("wkhtmltopdf")
    if wk:
        print("  (WeasyPrint not available - using wkhtmltopdf)", file=sys.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp, "in.html"), Path(tmp, "out.pdf")
            src.write_text(html_doc, encoding="utf-8")
            proc = subprocess.run(
                [wk, "--quiet", "--enable-local-file-access", "--page-size", "A4",
                 "--margin-top", "20mm", "--margin-bottom", "20mm",
                 "--margin-left", "18mm", "--margin-right", "18mm", str(src), str(dst)],
                capture_output=True, text=True,
            )
            if not dst.exists():
                sys.exit(f"wkhtmltopdf failed:\n{proc.stderr}")
            return dst.read_bytes()

    sys.exit(
        "No PDF engine found. Install one of:\n"
        "  pip install weasyprint          (recommended)\n"
        "  or install the wkhtmltopdf binary and put it on your PATH"
    )


# --------------------------------------------------------------------------- #
# Assemble final PDF
# --------------------------------------------------------------------------- #
def assemble(pdf_bytes: bytes, title: str, attachments: dict, append_pdfs: bool, out_path: Path):
    writer = PdfWriter(clone_from=PdfReader(BytesIO(pdf_bytes)))
    writer.add_metadata({"/Title": title, "/Producer": "md2pdf.py"})

    attached, appended = [], []
    for path, info in attachments.items():
        if append_pdfs and path.suffix.lower() == ".pdf":
            try:
                writer.append(str(path))
                appended.append(path.name)
                continue
            except Exception as exc:  # corrupt / encrypted PDF -> fall back to attaching
                print(f"  [warn] could not append {path.name} ({exc}); attaching instead",
                      file=sys.stderr)
        writer.add_attachment(info["name"], path.read_bytes())
        attached.append(info["name"])

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "wb") as fh:
        writer.write(fh)
    return attached, appended


def main():
    ap = argparse.ArgumentParser(description="Convert Markdown to PDF, including local images and linked files.")
    ap.add_argument("markdown_file", type=Path, help="path to the .md file")
    ap.add_argument("-o", "--output", type=Path, help="output PDF path (default: next to the .md file)")
    ap.add_argument("--append-pdfs", action="store_true",
                    help="merge linked local PDFs onto the end instead of attaching them")
    ap.add_argument("--no-math", action="store_true",
                    help="don't typeset LaTeX math; leave $...$ as plain text")
    ap.add_argument("--no-attach", action="store_true",
                    help="only embed images; don't attach linked files")
    args = ap.parse_args()

    md_path = args.markdown_file.resolve()
    if not md_path.is_file():
        sys.exit(f"File not found: {md_path}")
    out_path = (args.output or md_path.with_suffix(".pdf")).resolve()

    print(f"Converting {md_path.name} ...")
    html_doc, title, attachments = build_html(md_path, attach=not args.no_attach,
                                              append_pdfs=args.append_pdfs, math=not args.no_math)
    pdf_bytes = html_to_pdf(html_doc, md_path.parent)
    attached, appended = assemble(pdf_bytes, title, attachments, args.append_pdfs, out_path)

    print(f"Wrote {out_path}")
    if attached:
        print("  Attached files: " + ", ".join(attached))
    if appended:
        print("  Appended PDFs:  " + ", ".join(appended))


if __name__ == "__main__":
    main()

# #!/usr/bin/env python3
# """
# md2pdf.py - Convert a Markdown file to PDF, bundling everything it references.

# What "attachments included" means here:
#   * Local images  (![alt](pics/chart.png))  -> embedded directly into the page.
#   * Local files   ([data](data/sales.csv))  -> embedded in the PDF as real file
#                                                attachments (the paperclip panel
#                                                in Acrobat / Preview / Chrome),
#                                                and listed in an "Attachments"
#                                                section at the end of the document.
#   * Local PDFs    ([report](report.pdf))    -> same as above, or with
#                                                --append-pdfs their pages are
#                                                merged onto the end of the output.
#   * Web URLs and #anchors are left alone.

# Install:
#     pip install markdown pypdf weasyprint

#     WeasyPrint needs the Pango library on some systems (see
#     https://doc.courtbouillon.org/weasyprint/stable/first_steps.html).
#     If WeasyPrint can't be imported, the script falls back to `wkhtmltopdf`
#     when it is on your PATH.

# Usage:
#     python md2pdf.py notes.md
#     python md2pdf.py notes.md -o out/notes.pdf
#     python md2pdf.py notes.md --append-pdfs
#     python md2pdf.py notes.md --no-attach
# """

# import argparse
# import base64
# import html as html_lib
# import mimetypes
# import re
# import shutil
# import subprocess
# import sys
# import tempfile
# from io import BytesIO
# from pathlib import Path
# from urllib.parse import unquote, urlparse

# import markdown
# from pypdf import PdfReader, PdfWriter

# try:
#     from weasyprint import HTML as WeasyHTML
# except (ImportError, OSError):  # OSError = Pango/GLib missing on this machine
#     WeasyHTML = None


# CSS = """
# @page { size: A4; margin: 2cm 1.8cm; }
# body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
#        font-size: 11pt; line-height: 1.5; color: #1a1a1a; }
# h1, h2, h3, h4 { line-height: 1.25; margin: 1.4em 0 0.5em; page-break-after: avoid; }
# h1 { font-size: 22pt; border-bottom: 1px solid #ccc; padding-bottom: 0.2em; }
# h2 { font-size: 17pt; border-bottom: 1px solid #e3e3e3; padding-bottom: 0.15em; }
# h3 { font-size: 14pt; }
# p, li { orphans: 3; widows: 3; }
# a { color: #0b5fb0; text-decoration: none; }
# img { max-width: 100%; height: auto; }
# code { font-family: Menlo, Consolas, "Courier New", monospace; font-size: 9.5pt;
#        background: #f3f3f3; padding: 0.1em 0.3em; border-radius: 3px; }
# pre { background: #f6f6f6; border: 1px solid #e1e1e1; border-radius: 4px;
#       padding: 0.7em 0.9em; white-space: pre-wrap; word-wrap: break-word;
#       page-break-inside: avoid; }
# pre code { background: none; padding: 0; }
# blockquote { margin: 1em 0; padding: 0.1em 1em; color: #555; border-left: 4px solid #ddd; }
# table { border-collapse: collapse; width: 100%; margin: 1em 0; }
# th, td { border: 1px solid #d0d0d0; padding: 0.4em 0.6em; text-align: left; vertical-align: top; }
# th { background: #f0f0f0; }
# tr { page-break-inside: avoid; }
# hr { border: 0; border-top: 1px solid #ddd; margin: 1.5em 0; }
# .attachments { margin-top: 2.5em; padding-top: 0.5em; border-top: 2px solid #ccc; }
# .attachments li { margin: 0.2em 0; }
# .attachments .src { color: #777; font-size: 9pt; }
# """

# IMG_RE = re.compile(r'(<img\b[^>]*?\bsrc=")([^"]+)(")', re.IGNORECASE)
# A_RE = re.compile(r'<a\b([^>]*?)\bhref="([^"]*)"([^>]*)>(.*?)</a>', re.IGNORECASE | re.DOTALL)


# # --------------------------------------------------------------------------- #
# # Helpers
# # --------------------------------------------------------------------------- #
# def local_path(ref: str, base_dir: Path):
#     """Return a resolved Path if `ref` points at a local file, else None."""
#     ref = ref.strip()
#     if not ref or ref.startswith("#"):
#         return None
#     parsed = urlparse(ref)
#     if parsed.scheme and len(parsed.scheme) > 1 and parsed.scheme != "file":
#         return None  # http:, https:, mailto:, data:, ...  (len>1 skips "C:" drives)
#     raw = parsed.path if parsed.scheme == "file" else ref.split("#", 1)[0].split("?", 1)[0]
#     raw = unquote(raw)
#     if not raw:
#         return None
#     p = Path(raw)
#     return (p if p.is_absolute() else base_dir / p).resolve()


# def to_data_uri(path: Path) -> str:
#     mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
#     return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


# def human_size(n: int) -> str:
#     return f"{n} bytes" if n < 1024 else f"{n / 1024:.1f} KB"


# def unique_name(name: str, used: set) -> str:
#     """Avoid two attachments with the same filename."""
#     if name not in used:
#         return name
#     stem, suffix = Path(name).stem, Path(name).suffix
#     i = 2
#     while f"{stem}_{i}{suffix}" in used:
#         i += 1
#     return f"{stem}_{i}{suffix}"


# # --------------------------------------------------------------------------- #
# # Markdown -> HTML (inlining images, collecting attachments)
# # --------------------------------------------------------------------------- #
# def build_html(md_path: Path, attach: bool, append_pdfs: bool = False):
#     base_dir = md_path.parent
#     text = md_path.read_text(encoding="utf-8")

#     body = markdown.markdown(
#         text,
#         extensions=["extra", "sane_lists", "toc", "nl2br"],
#         output_format="html5",
#     )

#     # 1) Embed local images as data URIs so they always render.
#     def embed_img(m):
#         path = local_path(m.group(2), base_dir)
#         if path is None:
#             return m.group(0)
#         if not path.is_file():
#             print(f"  [warn] image not found, left as-is: {m.group(2)}", file=sys.stderr)
#             return m.group(0)
#         return f"{m.group(1)}{to_data_uri(path)}{m.group(3)}"

#     body = IMG_RE.sub(embed_img, body)

#     # 2) Collect links to local files (skip links that wrap an <img>; those are images).
#     attachments = {}  # resolved Path -> {"name": str, "label": str, "ref": str}
#     used_names = set()

#     def handle_link(m):
#         pre, href, post, inner = m.group(1), m.group(2), m.group(3), m.group(4)
#         path = local_path(href, base_dir)
#         if path is None:
#             return m.group(0)
#         if not path.is_file():
#             print(f"  [warn] linked file not found, left as plain text: {href}", file=sys.stderr)
#             return inner  # drop the dead link, keep the text
#         if attach and path not in attachments:
#             name = unique_name(path.name, used_names)
#             used_names.add(name)
#             label = re.sub(r"<[^>]+>", "", inner).strip() or path.name
#             mode = "appended" if append_pdfs and path.suffix.lower() == ".pdf" else "attached"
#             attachments[path] = {"name": name, "label": label, "mode": mode}
#         # A file path means nothing inside a PDF, so turn the link into plain text + a marker.
#         return f"{inner} <small>({attachments[path]['mode']})</small>" if attach else inner

#     body = A_RE.sub(handle_link, body)

#     # 3) Appendix listing what was attached.
#     if attachments:
#         items = "".join(
#             f'<li>{html_lib.escape(info["label"])} &mdash; <code>{html_lib.escape(info["name"])}</code>'
#             f' <span class="src">({info["mode"]}, {human_size(p.stat().st_size)})</span></li>'
#             for p, info in attachments.items()
#         )
#         body += (
#             '<div class="attachments"><h2>Attachments</h2>'
#             "<p>Files marked &ldquo;attached&rdquo; are embedded in this PDF: open your "
#             "viewer&rsquo;s attachments panel (paperclip icon) to save them. "
#             "Files marked &ldquo;appended&rdquo; are included as pages at the end.</p>"
#             f"<ul>{items}</ul></div>"
#         )

#     title_match = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.IGNORECASE | re.DOTALL)
#     title = re.sub(r"<[^>]+>", "", title_match.group(1)).strip() if title_match else md_path.stem

#     html_doc = (
#         "<!DOCTYPE html><html><head><meta charset='utf-8'>"
#         f"<title>{html_lib.escape(title)}</title><style>{CSS}</style></head>"
#         f"<body>{body}</body></html>"
#     )
#     return html_doc, title, attachments


# # --------------------------------------------------------------------------- #
# # HTML -> PDF bytes
# # --------------------------------------------------------------------------- #
# def html_to_pdf(html_doc: str, base_dir: Path) -> bytes:
#     if WeasyHTML is not None:
#         return WeasyHTML(string=html_doc, base_url=str(base_dir)).write_pdf()

#     wk = shutil.which("wkhtmltopdf")
#     if wk:
#         print("  (WeasyPrint not available - using wkhtmltopdf)", file=sys.stderr)
#         with tempfile.TemporaryDirectory() as tmp:
#             src, dst = Path(tmp, "in.html"), Path(tmp, "out.pdf")
#             src.write_text(html_doc, encoding="utf-8")
#             proc = subprocess.run(
#                 [wk, "--quiet", "--enable-local-file-access", "--page-size", "A4",
#                  "--margin-top", "20mm", "--margin-bottom", "20mm",
#                  "--margin-left", "18mm", "--margin-right", "18mm", str(src), str(dst)],
#                 capture_output=True, text=True,
#             )
#             if not dst.exists():
#                 sys.exit(f"wkhtmltopdf failed:\n{proc.stderr}")
#             return dst.read_bytes()

#     sys.exit(
#         "No PDF engine found. Install one of:\n"
#         "  pip install weasyprint          (recommended)\n"
#         "  or install the wkhtmltopdf binary and put it on your PATH"
#     )


# # --------------------------------------------------------------------------- #
# # Assemble final PDF
# # --------------------------------------------------------------------------- #
# def assemble(pdf_bytes: bytes, title: str, attachments: dict, append_pdfs: bool, out_path: Path):
#     writer = PdfWriter(clone_from=PdfReader(BytesIO(pdf_bytes)))
#     writer.add_metadata({"/Title": title, "/Producer": "md2pdf.py"})

#     attached, appended = [], []
#     for path, info in attachments.items():
#         if append_pdfs and path.suffix.lower() == ".pdf":
#             try:
#                 writer.append(str(path))
#                 appended.append(path.name)
#                 continue
#             except Exception as exc:  # corrupt / encrypted PDF -> fall back to attaching
#                 print(f"  [warn] could not append {path.name} ({exc}); attaching instead",
#                       file=sys.stderr)
#         writer.add_attachment(info["name"], path.read_bytes())
#         attached.append(info["name"])

#     out_path.parent.mkdir(parents=True, exist_ok=True)
#     with open(out_path, "wb") as fh:
#         writer.write(fh)
#     return attached, appended


# def main():
#     ap = argparse.ArgumentParser(description="Convert Markdown to PDF, including local images and linked files.")
#     ap.add_argument("markdown_file", type=Path, help="path to the .md file")
#     ap.add_argument("-o", "--output", type=Path, help="output PDF path (default: next to the .md file)")
#     ap.add_argument("--append-pdfs", action="store_true",
#                     help="merge linked local PDFs onto the end instead of attaching them")
#     ap.add_argument("--no-attach", action="store_true",
#                     help="only embed images; don't attach linked files")
#     args = ap.parse_args()

#     md_path = args.markdown_file.resolve()
#     if not md_path.is_file():
#         sys.exit(f"File not found: {md_path}")
#     out_path = (args.output or md_path.with_suffix(".pdf")).resolve()

#     print(f"Converting {md_path.name} ...")
#     html_doc, title, attachments = build_html(md_path, attach=not args.no_attach,
#                                               append_pdfs=args.append_pdfs)
#     pdf_bytes = html_to_pdf(html_doc, md_path.parent)
#     attached, appended = assemble(pdf_bytes, title, attachments, args.append_pdfs, out_path)

#     print(f"Wrote {out_path}")
#     if attached:
#         print("  Attached files: " + ", ".join(attached))
#     if appended:
#         print("  Appended PDFs:  " + ", ".join(appended))


# if __name__ == "__main__":
#     main()