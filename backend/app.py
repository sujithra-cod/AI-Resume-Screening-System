from flask import Flask, request, jsonify
from flask_cors import CORS
import os

from auth import auth
from database import (
    create_tables,
    add_history,
    connect,
    get_history,
    delete_history
)

from utils import extract_resume_text
from matcher import calculate_score
from jobrole import predict_job_role

app = Flask(__name__)
CORS(
    app,
    resources={r"/*": {"origins": "*"}}
)
create_tables()
app.register_blueprint(auth)


@app.route("/")
def home():
    return "AI Resume Screening System Running"


@app.route("/match", methods=["POST"])
def match_resume():

    if "resume" not in request.files:
        return jsonify({"error": "Resume not found"}), 400

    file = request.files["resume"]
    job_description = request.form.get("job_description", "")

    os.makedirs("resumes", exist_ok=True)

    filepath = os.path.join("resumes", file.filename)
    file.save(filepath)

    resume_text = extract_resume_text(filepath)

    result = calculate_score(
        resume_text,
        job_description
    )
    job = predict_job_role(resume_text)
    job_role = job["best_role"]
   
    add_history(
        file.filename,
        result["score"],
        result["recommendation"],
        ",".join(result["matched_skills"]),
        ",".join(result["missing_skills"]),
        job_role
    )
    result["job_role"] = job_role
    return jsonify(result)

@app.route("/predict-role", methods=["POST"])
def predict_role():

    if "resume" not in request.files:
        return jsonify({"error": "Resume not found"}), 400

    file = request.files["resume"]

    os.makedirs("resumes", exist_ok=True)

    filepath = os.path.join(
        "resumes",
        file.filename
    )

    file.save(filepath)

    resume_text = extract_resume_text(filepath)

    result = predict_job_role(resume_text)

    return jsonify(result)
# -----------------------------
# Resume History
# -----------------------------
@app.route("/history", methods=["GET"])
def history():

    rows = get_history()

    data = []

    for row in rows:

        data.append({
            "id": row[0],
            "filename": row[1],
            "score": row[2],
            "recommendation": row[3],
            "matched_skills": row[4],
            "missing_skills": row[5],
            "job_role": row[6],
            "date": row[7]
        })

    return jsonify(data)
# -----------------------------
# Single Report
# -----------------------------
@app.route("/report/<int:report_id>", methods=["GET"])
def report(report_id):

    db = connect()

    row = db.execute(
        "SELECT * FROM history WHERE id=?",
        (report_id,)
    ).fetchone()

    db.close()

    if row is None:
        return jsonify({"success": False}), 404

    return jsonify({
        "id": row[0],
        "filename": row[1],
        "score": row[2],
        "recommendation": row[3],
        "matched_skills": row[4],
        "missing_skills": row[5],
        "job_role": row[6],
        "date": row[7]
    })


# -----------------------------
# Delete Report
# -----------------------------
@app.route("/history/<int:report_id>", methods=["DELETE"])
def delete(report_id):

    delete_history(report_id)

    return jsonify({
        "success": True
    })


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard", methods=["GET"])
def dashboard():

    db = connect()

    total = db.execute(
        "SELECT COUNT(*) FROM history"
    ).fetchone()[0]

    avg = db.execute(
        "SELECT AVG(score) FROM history"
    ).fetchone()[0]

    best = db.execute(
        "SELECT MAX(score) FROM history"
    ).fetchone()[0]

    last = db.execute(
        """
        SELECT filename
        FROM history
        ORDER BY id DESC
        LIMIT 1
        """
    ).fetchone()

    db.close()

    return jsonify({

        "resume_count": total,

        "average_score": round(avg or 0, 2),

        "best_score": best or 0,

        "last_analysis":
        last[0] if last else "--"

    })


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":

    app.run(debug=True)