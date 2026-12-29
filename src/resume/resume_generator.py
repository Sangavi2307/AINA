
from src.ai.ai_manager import ask_aina
from src.memory.profile_manager import get_profile


def generate_resume(job_title, job_description):

    profile = get_profile()

    if not profile:
        raise ValueError(
            "Please upload your previous resume or complete your profile first."
        )

    prompt = f"""
You are AINA AI, a professional resume writer.

Create an ATS-friendly resume for the target job.

TARGET JOB:
{job_title}

JOB DESCRIPTION:
{job_description}

CANDIDATE PROFILE:
{profile}

IMPORTANT RULES:
1. Use only information provided in the candidate profile.
2. Never invent qualifications, skills, projects or experience.
3. Do not add fake achievements or metrics.
4. Focus on relevant skills and projects.
5. Use professional and natural language.
6. Use clear ATS-friendly headings.
7. Do not use tables, columns, icons or graphics.
8. Do not include information that is not available.
9. Keep the resume suitable for the candidate's actual experience.
10. Return the complete resume as plain text.

Suggested sections:
- Full Name and Contact Details
- Professional Summary
- Technical Skills
- Education
- Projects
- Internship / Experience
- Certifications

Create the resume now.
"""

    resume, provider = ask_aina(prompt)

    if not resume or not resume.strip():
        raise RuntimeError("AINA could not generate the resume.")

    return resume, provider
