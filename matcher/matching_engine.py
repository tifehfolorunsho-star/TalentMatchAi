
import numpy as np

from .embedding_engine import generate_embedding


def calculate_similarity(cv_text, job_description):
    """
    Compare a CV with a job description using cosine similarity.

    Args:
        cv_text (str): Extracted CV text.
        job_description (str): Job description text.

    Returns:
        float: Cosine similarity score.
    """

    if not cv_text.strip():
        raise ValueError("CV text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    # Convert both documents into numerical embeddings
    cv_embedding = generate_embedding(cv_text)
    job_embedding = generate_embedding(job_description)

    # Calculate cosine similarity
    similarity = np.dot(cv_embedding, job_embedding)

    return float(similarity)
