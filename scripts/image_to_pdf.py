import argparse
import os
import sys

import img2pdf


def images_to_pdf(input_dir, output_dir=None, output_name=None):
    if not os.path.exists(input_dir):
        raise FileNotFoundError(f"Input directory does not exist: {input_dir}")
    if not os.path.isdir(input_dir):
        raise NotADirectoryError(f"Input path is not a directory: {input_dir}")

    if output_dir is None:
        output_dir = input_dir

    if os.path.exists(output_dir) and not os.path.isdir(output_dir):
        raise NotADirectoryError(f"Output path is not a directory: {output_dir}")
    os.makedirs(output_dir, exist_ok=True)

    if output_name:
        pdf_name = (
            output_name
            if output_name.lower().endswith(".pdf")
            else f"{output_name}.pdf"
        )
    else:
        dir_name = os.path.basename(os.path.abspath(input_dir)) or "output"
        pdf_name = f"{dir_name}.pdf"

    output_path = os.path.join(output_dir, pdf_name)

    # Supported image extensions
    valid_extensions = (".jpg", ".jpeg", ".png")

    # Collect and sort image paths to ensure correct order in PDF
    image_paths = [
        path
        for f in sorted(os.listdir(input_dir))
        if f.lower().endswith(valid_extensions)
        and os.path.isfile(path := os.path.join(input_dir, f))
    ]

    if not image_paths:
        print("No valid images found in the directory.")
        return None

    # Create the PDF
    with open(output_path, "wb") as f:
        f.write(img2pdf.convert(image_paths))

    print(f"Successfully created: {output_path}")
    return output_path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Convert images (.jpg, .jpeg, .png) in a directory to a single PDF."
    )
    parser.add_argument(
        "input_dir",
        help="Path to the directory containing images.",
    )
    parser.add_argument(
        "output_dir",
        nargs="?",
        default=None,
        help="Optional output directory (defaults to input_dir).",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        dest="output_dir_opt",
        default=None,
        help="Optional output directory (alternative to positional output_dir).",
    )
    parser.add_argument(
        "-n",
        "--name",
        default=None,
        help="Optional output PDF filename (defaults to <input_dir_name>.pdf).",
    )

    args = parser.parse_args()
    if args.output_dir is not None and args.output_dir_opt is not None:
        parser.error(
            "Specify output directory either positionally or with -o/--output-dir, not both."
        )
    return args


def main():
    args = parse_args()
    output_dir = (
        args.output_dir_opt if args.output_dir_opt is not None else args.output_dir
    )
    try:
        images_to_pdf(args.input_dir, output_dir, args.name)
    except (FileNotFoundError, NotADirectoryError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
