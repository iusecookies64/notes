"""Convert PDF pages to PNG images in an `extracted` folder next to the PDF.

Usage:
    python3 convert_pdf_to_images.py /absolute/path/to/file.pdf [offset]

Arguments:
    pdf_path  Absolute path to the input PDF file.
    offset    Optional integer added to 1-based PDF page numbers (default: 0).
              Negative resulting page numbers are allowed (e.g., -2.png, 0.png, 1.png).

Output:
    <pdf_dir>/extracted/<page_num>.png
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

DPI = 300


def convert_with_pymupdf(pdf_path: Path, out_dir: Path, offset: int, skip: int, limit: int) -> int:
    import fitz  # PyMuPDF

    out_dir.mkdir(parents=True, exist_ok=True)
    with fitz.open(pdf_path) as doc:
        for i, page in enumerate(doc, start=1):
            if skip != 0 and i + offset <= skip:
                continue
            if limit != 0 and i + offset > limit:
                break
            pix = page.get_pixmap(dpi=DPI)
            out = out_dir / f"{i + offset}.png"
            pix.save(out)
            print(f"Wrote {out}")
        return len(doc)


def convert_with_pdftoppm(pdf_path: Path, out_dir: Path, offset: int) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out_dir) as tmp_dir:
        prefix = str(Path(tmp_dir) / "page")
        subprocess.run(
            ["pdftoppm", "-png", "-r", str(DPI), str(pdf_path), prefix],
            check=True,
        )
        files = sorted(
            Path(tmp_dir).glob("page-*.png"),
            key=lambda p: int(p.stem.rsplit("-", 1)[-1]),
        )
        for f in files:
            num = int(f.stem.rsplit("-", 1)[-1])
            new = out_dir / f"{num + offset}.png"
            f.replace(new)
            print(f"Wrote {new}")
        return len(files)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert PDF pages to <page_num>.png images in <pdf_dir>/extracted."
    )
    parser.add_argument(
        "pdf_path",
        type=Path,
        help="Absolute path to the input PDF file.",
    )
    parser.add_argument(
        "offset",
        nargs="?",
        type=int,
        default=0,
        help="Optional integer offset added to 1-based PDF page numbers (default: 0).",
    )
    parser.add_argument(
        "skip",
        nargs="?",
        type=int,
        default=0,
        help="Optional integer skip, used to skip initial page numbers (default: 0).",
    )
    parser.add_argument(
        "limit",
        nargs="?",
        type=int,
        default=0,
        help="Optional integer limit, used to limit the page numbers (default: 0).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    pdf_path: Path = args.pdf_path
    offset: int = args.offset
    skip: int = args.skip
    limit: int = args.limit

    if not pdf_path.is_absolute():
        print(f"Expected an absolute PDF path: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    if not pdf_path.is_file():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    out_dir = pdf_path.parent / "extracted"
    try:
        n = convert_with_pymupdf(pdf_path, out_dir, offset, skip, limit)
        print(f"Done via PyMuPDF: {n} pages -> {out_dir}")
    except ImportError:
        print("PyMuPDF not installed, trying pdftoppm...", file=sys.stderr)
        try:
            n = convert_with_pdftoppm(pdf_path, out_dir, offset)
            print(f"Done via pdftoppm: {n} pages -> {out_dir}")
        except FileNotFoundError:
            print(
                "Neither PyMuPDF nor pdftoppm found.\n"
                "Install one with: pip install pymupdf",
                file=sys.stderr,
            )
            sys.exit(1)


if __name__ == "__main__":
    main()