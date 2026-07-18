"""
Test PDF Parser

Run:
python tests/test_pdf_parser.py

Enter the full path of any PDF when prompted.
"""

from pathlib import Path

from utils.pdf_parser import extract_text_from_pdf


def main():

    print("=" * 80)
    print("PDF PARSER TEST")
    print("=" * 80)

    pdf_path = input("\nEnter the path to a PDF file: ").strip()

    if not pdf_path:
        print("\n❌ No file path provided.")
        return

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        print(f"\n❌ File not found:\n{pdf_path}")
        return

    if pdf_path.suffix.lower() != ".pdf":
        print("\n❌ The selected file is not a PDF.")
        return

    try:
        with pdf_path.open("rb") as pdf_file:
            text = extract_text_from_pdf(pdf_file)

        print("\n" + "=" * 80)
        print("PDF TEXT (First 3000 Characters)")
        print("=" * 80)

        if text.strip():
            print(text[:3000])
            print("\n")
            print("=" * 80)
            print(f"Successfully extracted {len(text)} characters.")
            print("=" * 80)
        else:
            print("⚠ No text could be extracted from this PDF.")

    except Exception as e:
        print(f"\n❌ Error while reading PDF:\n{e}")


if __name__ == "__main__":
    main()