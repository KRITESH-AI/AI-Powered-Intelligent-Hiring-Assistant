import fitz


def extract_text_from_pdf(uploaded_file) -> str:
    """
    Extract text from an uploaded PDF file.

    Args:
        uploaded_file: Streamlit uploaded file object

    Returns:
        Extracted text from the PDF.
    """

    pdf_bytes = uploaded_file.read()

    document = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text.strip()