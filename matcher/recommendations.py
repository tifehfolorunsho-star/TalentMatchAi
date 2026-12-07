
def generate_recommendations(skill_results):
    """
    Generate CV improvement recommendations
    based on the skills comparison.

    Args:
        skill_results (dict): Results from compare_skills().

    Returns:
        list: Recommendations for improving the CV.
    """

    recommendations = []

    matched_skills = skill_results["matched_skills"]
    missing_skills = skill_results["missing_skills"]

    # Recognize skills that already match
    if matched_skills:
        recommendations.append(
            "Your CV already includes relevant skills such as: "
            + ", ".join(matched_skills)
            + ". Make sure your experience demonstrates how you used them."
        )

    # Identify skills not found in the CV
    if missing_skills:
        recommendations.append(
            "The following job requirements were not identified in your CV: "
            + ", ".join(missing_skills)
            + ". If you have experience with these skills, consider adding "
            "relevant projects or examples."
        )

    # Give advice when no skills were matched
    if not matched_skills:
        recommendations.append(
            "Your CV does not currently show any recognized skills "
            "that match the job description. Review your CV and highlight "
            "relevant experience where appropriate."
        )

    # General CV improvement advice
    recommendations.append(
        "Use clear bullet points to describe your achievements, "
        "the tools you used, and the results of your work."
    )

    recommendations.append(
        "Tailor your CV to the job description while keeping all "
        "information accurate and truthful."
    )

    return recommendations
