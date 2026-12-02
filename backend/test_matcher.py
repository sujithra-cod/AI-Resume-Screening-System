from utils import extract_docx_text
from matcher import calculate_score

resume_text = extract_docx_text("../resumes/sample_resume.docx")

job_description = """
Python Developer

Skills Required:
Python
Flask
SQL
Machine Learning
Git
REST API
"""

score = calculate_score(resume_text, job_description)

print(f"Match Score: {score}%")