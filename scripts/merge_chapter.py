"""Merge numbered section drafts into one Markdown chapter and Skeleton Index.

Supply 01.md, 01.index.md, 02.md, 02.index.md, etc. in reading order.
The merger adds section dividers and the single top-level index heading.
After successful publication it removes the merged drafts unless --keep-drafts
is set. Existing output files are never overwritten.
"""

import argparse
from errno import ENOTEMPTY
from pathlib import Path
from tempfile import TemporaryDirectory


DIVIDER = "\n\n---\n\n"


def merge(work: Path, target: Path, sections: int, *, keep_drafts: bool = False) -> Path:
    if sections < 1:
        raise ValueError("Supply a positive section count.")
    if target.suffix.lower() != ".md":
        raise ValueError("Supply an output filename ending in .md.")
    if target.exists():
        raise FileExistsError(f"Output already exists: {target}")
    paths = []

    def assemble(suffix: str, separator: str) -> str:
        parts = []
        for number in range(1, sections + 1):
            path = work / f"{number:02d}{suffix}"
            part = path.read_text(encoding="utf-8").strip("\n")
            if not part.strip():
                raise ValueError(f"Empty draft: {path}")
            parts.append(part)
            paths.append(path)
        return separator.join(parts)

    body = assemble(".md", DIVIDER)
    index = assemble(".index.md", "\n\n")
    note = body + DIVIDER + "# Skeleton Index\n\n" + index + "\n"

    # Publish only a complete file. A hard link cannot overwrite an existing note.
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target.parent) as staging:
        ready = Path(staging) / "chapter.md"
        ready.write_text(note, encoding="utf-8")
        target.hardlink_to(ready)

    if keep_drafts:
        return target
    for path in paths:
        path.unlink()
    try:
        work.rmdir()
    except OSError as error:
        if error.errno != ENOTEMPTY:
            raise
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--work-dir", required=True, type=Path, help="Chapter draft directory")
    parser.add_argument("--output", required=True, type=Path, help="New Markdown file path")
    parser.add_argument("--sections", required=True, type=int, help="Expected number of draft pairs")
    parser.add_argument("--keep-drafts", action="store_true", help="Retain drafts after merging")
    args = parser.parse_args()
    try:
        print(merge(args.work_dir, args.output, args.sections, keep_drafts=args.keep_drafts))
    except (OSError, ValueError) as error:
        parser.error(str(error))
