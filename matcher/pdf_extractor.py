
from pypdf import PdfReader
from pypdf.errors import PdfReadError


def extract_text_from_pdf(file):
    """
    Extract readable text from an uploaded PDF CV.

    Args:
        file: Uploaded PDF file object.

    Returns:
        str: Extracted text from the PDF.

    Raises:
        ValueError: If the PDF is invalid or contains no readable text.
    """

    try:
        reader = PdfReader(file)

        if len(reader.pages) == 0:
            raise ValueError("The uploaded PDF contains no pages.")

        extracted_text = []

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                extracted_text.append(page_text)

        full_text = "\n".join(extracted_text).strip()

        if not full_text:
            raise ValueError(
                "No readable text was found in this PDF. "
                "It may be a scanned document."
            )

        return full_text

    except PdfReadError as error:
        raise ValueError("The uploaded PDF is damaged or invalid.") from error
