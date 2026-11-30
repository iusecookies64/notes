from pathlib import Path
from pypdf import PdfReader


def extract_pdfs_to_txt(directory: str) -> None:
    folder = Path(directory)
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a valid directory: {folder}")

    for pdf_path in sorted(folder.glob("*.pdf")):
        reader = PdfReader(pdf_path)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        txt_path = pdf_path.with_suffix(".txt")
        txt_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    input_path = "/home/iusecookies64/Desktop/Tushar/notes/tempp/Trimester IV/Deep Learning/Week 5"
    extract_pdfs_to_txt(input_path)