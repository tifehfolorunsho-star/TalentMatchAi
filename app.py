
from flask import Flask, render_template, request

from matcher.pdf_extractor import extract_text_from_pdf
from matcher.text_preprocessor import preprocess_text
from matcher.matching_engine import calculate_similarity
from matcher.skills_extractor import compare_skills
from matcher.recommendations import generate_recommendations


app = Flask(__name__)

# Configure maximum upload size: 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    try:
        # Get uploaded CV and job description
        cv_file = request.files.get("cv")
        job_description = request.form.get("job_description", "")

        # Validate user input
        if not cv_file or not cv_file.filename:
            return "Please upload your CV.", 400

        if not cv_file.filename.lower().endswith(".pdf"):
            return "Please upload a PDF file.", 400

        if not job_description.strip():
            return "Please enter a job description.", 400

        # Extract text from the CV
        cv_text = extract_text_from_pdf(cv_file)

        # Clean both documents
        clean_cv = preprocess_text(cv_text)
        clean_job = preprocess_text(job_description)

        # Calculate semantic similarity
        similarity = calculate_similarity(
            clean_cv,
            clean_job
        )

        # Compare skills
        skill_results = compare_skills(
            clean_cv,
            clean_job
        )

        # Generate recommendations
        recommendations = generate_recommendations(
            skill_results
        )

        # Prepare results for the results page
        results = {
            "similarity": round(similarity, 4),
            "skills": skill_results,
            "recommendations": recommendations
        }

        return render_template(
            "results.html",
            results=results
        )

    except ValueError as error:
        return str(error), 400

    except Exception:
        app.logger.exception("An unexpected analysis error occurred.")
        return "Something went wrong while analysing your CV.", 500


@app.errorhandler(413)
def file_too_large(error):
    return "Your CV exceeds the 5 MB upload limit.", 413


if __name__ == "__main__":
    app.run(debug=True)
