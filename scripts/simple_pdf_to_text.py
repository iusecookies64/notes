import argparse
import sys
from pathlib import Path
from pypdf import PdfReader


def extract_pdf_to_txt(pdf_path: Path) -> Path:
    reader = PdfReader(pdf_path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    txt_path = pdf_path.with_suffix(".txt")
    txt_path.write_text(text, encoding="utf-8")
    return txt_path


def extract_pdfs_to_txt(input_path: str | Path) -> None:
    target = Path(input_path)
    if target.is_file():
        if target.suffix.lower() != ".pdf":
            raise ValueError(f"Not a PDF file: {target}")
        pdf_paths = [target]
    elif target.is_dir():
        pdf_paths = sorted(target.glob("*.pdf"))
    else:
        raise FileNotFoundError(f"Path not found: {target}")

    for pdf_path in pdf_paths:
        txt_path = extract_pdf_to_txt(pdf_path)
        print(f"Extracted: {txt_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract text from a PDF file or all PDF files in a directory to .txt files."
    )
    parser.add_argument(
        "input_path",
        type=Path,
        help="Path to a PDF file or a directory containing PDF files.",
    )
    args = parser.parse_args()

    try:
        extract_pdfs_to_txt(args.input_path)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()