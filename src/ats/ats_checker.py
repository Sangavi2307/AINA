
from src.ai.ai_manager import ask_aina


def check_ats(resume, job_description):

    prompt = f"""
    You are an ATS resume compatibility analyst.

    Compare this resume with the job description.

    RESUME:
    {resume}

    JOB DESCRIPTION:
    {job_description}

    Analyse the following:

    1. Relevant keyword matching.
    2. Required skills matching.
    3. Education relevance.
    4. Project relevance.
    5. Resume section clarity.
    6. Missing important keywords.
    7. Formatting and readability suggestions.

    Give an estimated compatibility score out of 100.

    Explain how the score was calculated.
    Do not guarantee a real ATS score.
    Do not suggest adding skills the candidate does not have.

    Return a structured report.
    """

    result, provider = ask_aina(prompt)

    return result, provider
