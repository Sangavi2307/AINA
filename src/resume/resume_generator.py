
from src.ai.ai_manager import ask_aina
from src.memory.profile_manager import get_profile


def generate_resume(job_title, job_description):

    profile = get_profile()

    prompt = f"""
    Create a professional ATS-friendly resume.

    PERSONAL CAREER PROFILE:
    {profile}

    TARGET JOB:
    {job_title}

    JOB DESCRIPTION:
    {job_description}

    Instructions:
    - Use only the user's actual information.
    - Tailor the professional summary to the job.
    - Highlight relevant skills and projects.
    - Include relevant education and certifications.
    - Use clear ATS-friendly headings.
    - Do not invent experience or skills.
    - Do not claim expertise in skills not listed.
    - Return the resume as clean, structured text.
    """

    resume, provider = ask_aina(prompt)

    return resume, provider
