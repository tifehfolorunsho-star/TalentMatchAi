
import re


# Skills our first version knows how to recognize
SKILLS_DATABASE = [
    "python",
    "java",
    "javascript",
    "c++",
    "c#",
    "sql",
    "html",
    "css",
    "flask",
    "django",
    "fastapi",
    "machine learning",
    "deep learning",
    "natural language processing",
    "data analysis",
    "data science",
    "artificial intelligence",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "git",
    "github",
    "docker",
    "rest api",
    "communication",
    "problem solving",
    "teamwork",
    "project management"
]


def extract_skills(text):
    """
    Identify recognized skills in a document.

    Args:
        text (str): CV or job description text.

    Returns:
        list: Skills identified in the text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    found_skills = []

    normalized_text = text.lower()

    for skill in SKILLS_DATABASE:

        # Match complete words or phrases
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, normalized_text):
            found_skills.append(skill)

    return found_skills


def compare_skills(cv_text, job_description):
    """
    Compare skills found in a CV with job requirements.

    Returns:
        dict: Matched and missing skills.
    """

    cv_skills = set(extract_skills(cv_text))
    required_skills = set(extract_skills(job_description))

    matched_skills = sorted(cv_skills.intersection(required_skills))
    missing_skills = sorted(required_skills - cv_skills)

    return {
        "cv_skills": sorted(cv_skills),
        "required_skills": sorted(required_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
