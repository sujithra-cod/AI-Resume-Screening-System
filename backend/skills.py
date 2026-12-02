import re

SKILLS = [
    "python",
    "java",
    "c++",
    "c",
    "html",
    "css",
    "javascript",
    "flask",
    "sql",
    "mysql",
    "sqlite",
    "git",
    "github",
    "react",
    "aws",
    "docker",
    "communication",
    "excel",
    "word",
    "powerpoint",
    "flutter",
    "android",
    "linux",

    # Data / AI skills
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "statistics",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",

    # Data visualization
    "power bi",
    "tableau",

    # Testing / development
    "selenium",
    "testing",
    "automation",

    # Cloud / DevOps
    "azure",
    "kubernetes",

    # Security
    "cybersecurity",
    "network security"
]


def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS:

        pattern = (
            r"(?<![a-zA-Z0-9+#])"
            + re.escape(skill)
            + r"(?![a-zA-Z0-9+#])"
        )

        if re.search(pattern, text):
            found.append(skill)

    return found