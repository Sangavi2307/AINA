
from src.database.db_manager import get_connection


def save_profile(profile):
    connection = get_connection()

    connection.execute("""
        INSERT OR REPLACE INTO profile (
            id, full_name, email, phone, location,
            education, skills, projects, experience,
            certifications, career_interests, summary
        )
        VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        profile.get("full_name", ""),
        profile.get("email", ""),
        profile.get("phone", ""),
        profile.get("location", ""),
        profile.get("education", ""),
        profile.get("skills", ""),
        profile.get("projects", ""),
        profile.get("experience", ""),
        profile.get("certifications", ""),
        profile.get("career_interests", ""),
        profile.get("summary", "")
    ))

    connection.commit()
    connection.close()


def get_profile():
    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM profile WHERE id = 1"
    ).fetchone()

    connection.close()

    return dict(row) if row else {}
