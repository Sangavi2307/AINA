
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
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Draft'
        )
    """)

    # Add status to an existing database if necessary.
    columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(resume_history)"
        ).fetchall()
    ]

    if "status" not in columns:
        connection.execute("""
            ALTER TABLE resume_history
            ADD COLUMN status TEXT DEFAULT 'Draft'
        """)

    connection.commit()
    connection.close()


def save_resume(job_title, job_description, resume_content):

    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO resume_history
        (job_title, job_description, resume_content, status)
        VALUES (?, ?, ?, 'Draft')
    """, (job_title, job_description, resume_content))

    resume_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return resume_id


def update_resume(resume_id, resume_content):

    connection = get_connection()

    connection.execute("""
        UPDATE resume_history
        SET resume_content = ?
        WHERE id = ? AND status = 'Draft'
    """, (resume_content, resume_id))

    connection.commit()
    connection.close()


def approve_resume(resume_id):

    connection = get_connection()

    connection.execute("""
        UPDATE resume_history
        SET status = 'Approved'
        WHERE id = ? AND status = 'Draft'
    """, (resume_id,))

    connection.commit()
    connection.close()


def get_resume_history():

    connection = get_connection()

    rows = connection.execute("""
        SELECT *
        FROM resume_history
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]


def get_resume_by_id(resume_id):

    connection = get_connection()

    row = connection.execute("""
        SELECT *
        FROM resume_history
        WHERE id = ?
    """, (resume_id,)).fetchone()

    connection.close()

    return dict(row) if row else None
