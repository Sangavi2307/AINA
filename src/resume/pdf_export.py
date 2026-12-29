
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(resume_text):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    story = []

    for line in resume_text.splitlines():

        if line.strip():
            story.append(
                Paragraph(line, styles["Normal"])
            )
        else:
            story.append(Spacer(1, 8))

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()
