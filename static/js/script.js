
const cvInput = document.getElementById("cv");
const uploadTitle = document.getElementById("upload-title");
const uploadDescription = document.getElementById("upload-description");

const jobDescription = document.getElementById("job_description");
const characterCount = document.getElementById("character-count");

const uploadForm = document.querySelector(".analyzer-form");

// Display the selected filename
cvInput.addEventListener("change", function () {
    const file = cvInput.files[0];

    if (!file) {
        uploadTitle.textContent = "Choose your CV";
        uploadDescription.textContent =
            "Click here to browse PDF files · Maximum 5 MB";
        return;
    }

    uploadTitle.textContent = file.name;

    uploadDescription.textContent =
        (file.size / (1024 * 1024)).toFixed(2) + " MB selected";
});

// Count job description characters
jobDescription.addEventListener("input", function () {
    characterCount.textContent =
        jobDescription.value.length + " characters";
});

// Validate before submitting
uploadForm.addEventListener("submit", function (event) {
    const file = cvInput.files[0];

    if (!file) {
        alert("Please upload your CV.");
        event.preventDefault();
        return;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        alert("Please upload a PDF file.");
        event.preventDefault();
        return;
    }

    if (file.size > 5 * 1024 * 1024) {
        alert("Your CV must not exceed 5 MB.");
        event.preventDefault();
        return;
    }

    if (!jobDescription.value.trim()) {
        alert("Please enter a job description.");
        event.preventDefault();
    }
});
