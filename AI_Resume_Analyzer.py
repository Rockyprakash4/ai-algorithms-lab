
# pip install scikit-learn pypdf

from pypdf import PdfReader

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read resume PDF
def read_resume(file_path):

    reader = PdfReader(file_path)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    return resume_text.lower()


# Extract technical skills
def extract_skills(text):

    skills = [
        "python",
        "java",
        "javascript",
        "react",
        "django",
        "sql",
        "machine learning",
        "deep learning",
        "html",
        "css",
        "mongodb",
        "data analysis",
        "tensorflow",
        "git"
    ]

    found_skills = []

    for skill in skills:

        if skill in text:
            found_skills.append(skill)

    return found_skills


# Calculate resume matching score
def calculate_score(resume, job_description):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([
        resume,
        job_description
    ])

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )

    return similarity[0][0] * 100


# Main program
print("===== AI RESUME ANALYZER =====")

file_path = input("Enter resume PDF path: ")

try:

    # Read resume
    resume_text = read_resume(file_path)

    # Get job description
    print("\nEnter job description:")

    job_description = input().lower()

    # Extract skills
    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    # Find matching skills
    matching_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate score
    score = calculate_score(
        resume_text,
        job_description
    )

    # Display results
    print("\n===== ANALYSIS REPORT =====")

    print("Resume Skills:", resume_skills)

    print("Job Skills:", job_skills)

    print("Matching Skills:", matching_skills)

    print("Missing Skills:", missing_skills)

    print(
        "Resume Similarity Score:",
        round(score, 2), "%"
    )

except Exception as error:

    print("Error:", error)
