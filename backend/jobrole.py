from skills import extract_skills


# -----------------------------------------
# Job Roles and Required Skills
# -----------------------------------------

JOB_ROLES = {

    "Python Developer": [
        "python",
        "flask",
        "sql",
        "git"
    ],

    "Java Developer": [
        "java",
        "sql",
        "git"
    ],

    "Frontend Developer": [
        "html",
        "css",
        "javascript",
        "react"
    ],

    "Backend Developer": [
        "python",
        "flask",
        "sql",
        "mysql",
        "git"
    ],

    "Full Stack Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "python",
        "flask"
    ],

    "Flutter Developer": [
        "flutter",
        "android",
        "git"
    ],

    "Android Developer": [
        "java",
        "android",
        "git"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "git"
    ],

    "Software Engineer": [
        "python",
        "java",
        "c++",
        "git"
    ],

    "Data Analyst": [
        "sql",
        "excel",
        "python",
        "power bi",
        "tableau"
    ],

    "Data Scientist": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "statistics",
        "machine learning"
    ],

    "AI Engineer": [
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch"
    ],

    "Machine Learning Engineer": [
        "python",
        "machine learning",
        "scikit-learn",
        "tensorflow",
        "pytorch"
    ],

    "Cloud Engineer": [
        "aws",
        "linux",
        "docker",
        "git"
    ],

    "DevOps Engineer": [
        "git",
        "docker",
        "kubernetes",
        "aws"
    ],

    "Database Administrator": [
        "mysql",
        "sqlite",
        "sql",
        "linux"
    ],

    "SQL Developer": [
        "sql",
        "mysql",
        "git"
    ],

    "Cybersecurity Analyst": [
        "python",
        "linux",
        "cybersecurity",
        "network security"
    ],

    "QA Engineer": [
        "java",
        "testing",
        "selenium",
        "git"
    ],

    "Automation Tester": [
        "java",
        "selenium",
        "testing",
        "automation"
    ],

    "Business Analyst": [
        "excel",
        "communication",
        "sql",
        "power bi"
    ],

    "System Administrator": [
        "linux",
        "network security",
        "aws",
        "git"
    ],

    "Technical Support Engineer": [
        "communication",
        "linux",
        "network security"
    ],

    "UI/UX Designer": [
        "html",
        "css",
        "javascript"
    ],

    "Mobile App Developer": [
        "flutter",
        "android",
        "java",
        "git"
    ]
}


# -----------------------------------------
# Predict Top 4 Job Roles
# -----------------------------------------

def predict_job_role(resume_text):

    # Extract skills from resume
    skills = extract_skills(resume_text)

    # Convert resume skills to lowercase set
    resume_skills = set(
        skill.lower().strip()
        for skill in skills
    )

    results = []

    # -----------------------------------------
    # Check every job role
    # -----------------------------------------

    for role, required_skills in JOB_ROLES.items():

        required = set(
            skill.lower().strip()
            for skill in required_skills
        )

        # Find skills that exist in both
        matched = resume_skills.intersection(required)

        matched_count = len(matched)
        total_required = len(required)

        # Ignore roles with zero matching skills
        if matched_count == 0:
            continue

        # -----------------------------------------
        # Calculate Match Percentage
        # -----------------------------------------

        percentage = (
            matched_count / total_required
        ) * 100

        # Missing skills
        missing = required - resume_skills

        results.append({

            "role": role,

            "score": round(percentage, 2),

            "matched_skills": sorted(
                list(matched)
            ),

            "missing_skills": sorted(
                list(missing)
            ),

            "reason":
                "Your resume matches "
                + str(matched_count)
                + " of "
                + str(total_required)
                + " required skills."

        })


    # -----------------------------------------
    # Sort from highest score to lowest
    # -----------------------------------------

    results.sort(
        key=lambda x: (
            x["score"],
            len(x["matched_skills"])
        ),
        reverse=True
    )


    # -----------------------------------------
    # Keep only Top 4
    # -----------------------------------------

    top_roles = results[:4]


    # -----------------------------------------
    # If no suitable role
    # -----------------------------------------

    if not top_roles:

        return {

            "best_role": "No Suitable Role",

            "recommendations": []

        }


    # -----------------------------------------
    # Return Top 4
    # -----------------------------------------

    return {

        "best_role": top_roles[0]["role"],

        "recommendations": top_roles

    }