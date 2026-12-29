
from io import BytesIO
from docx import Document


def create_docx(resume_text):

    document = Document()

    for line in resume_text.splitlines():

        if line.strip():
            document.add_paragraph(line)

    buffer = BytesIO()

    document.save(buffer)

    buffer.seek(0)

    return buffer.getvalue()
