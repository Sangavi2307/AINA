
import sqlite3
from pathlib import Path

DB_PATH = Path("data/aina.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        str(DB_PATH),
        check_same_thread=False
    )

    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS profile (
            id INTEGER PRIMARY KEY,
            full_name TEXT,
            email TEXT,
            phone TEXT,
            location TEXT,
            education TEXT,
            skills TEXT,
            projects TEXT,
            experience TEXT,
            certifications TEXT,
            career_interests TEXT,
            summary TEXT
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS resume_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_title TEXT,
            job_description TEXT,
            resume_content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_resume(job_title, job_description, resume_content):
    connection = get_connection()

    connection.execute("""
        INSERT INTO resume_history
        (job_title, job_description, resume_content)
        VALUES (?, ?, ?)
    """, (job_title, job_description, resume_content))

    connection.commit()
    connection.close()


def get_resume_history():
    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM resume_history
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()
    return [dict(row) for row in rows]
