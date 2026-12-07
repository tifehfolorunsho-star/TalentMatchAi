
from sentence_transformers import SentenceTransformer


# Load the pretrained embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embedding(text):
    """
    Convert text into a numerical embedding.

    Args:
        text (str): Text to convert.

    Returns:
        numpy.ndarray: Numerical representation of the text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    embedding = model.encode(
        text,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding
