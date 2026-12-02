import requests

response = requests.post(
    "http://127.0.0.1:5000/match",
    json={
        "resume_path": "../resumes/sample_resume.docx",
        "job_description": """
        Python Developer
        Python
        Flask
        SQL
        Machine Learning
        Git
        """
    }
)

print(response.json())