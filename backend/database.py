import sqlite3

DATABASE = "resume.db"


def connect():
    return sqlite3.connect(DATABASE)


def create_tables():
    db = connect()
    cursor = db.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # Resume History Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        score REAL,
        recommendation TEXT,
        matched_skills TEXT,
        missing_skills TEXT,
        job_role TEXT,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    db.commit()
    db.close()


def add_history(filename, score, recommendation,
                matched_skills="", missing_skills="",
                job_role=""):

    db = connect()

    db.execute(
        """
        INSERT INTO history
        (filename,score,recommendation,matched_skills,missing_skills,job_role)
        VALUES(?,?,?,?,?,?)
        """,
        (
            filename,
            score,
            recommendation,
            matched_skills,
            missing_skills,
            job_role
        )
    )

    db.commit()
    db.close()


def get_history():

    db = connect()

    rows = db.execute(
        """
        SELECT *
        FROM history
        ORDER BY id DESC
        """
    ).fetchall()

    db.close()

    return rows


def delete_history(report_id):

    db = connect()

    db.execute(
        "DELETE FROM history WHERE id=?",
        (report_id,)
    )

    db.commit()
    db.close()