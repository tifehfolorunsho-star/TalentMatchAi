
import re


def preprocess_text(text):
    """
    Clean and normalize CV or job description text.

    Args:
        text (str): Raw extracted text.

    Returns:
        str: Cleaned text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    # Normalize repeated whitespace and line breaks
    text = re.sub(r"\s+", " ", text)

    # Remove unwanted control characters
    text = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", "", text)

    # Remove unnecessary spaces around punctuation
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)

    # Remove leading and trailing whitespace
    text = text.strip()

    return text
