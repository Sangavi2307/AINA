
from io import BytesIO
from docx import Document
from docx.shared import Pt


def create_docx(resume_text):

    document = Document()

    styles = document.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(10)

    for line in resume_text.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.isupper() and len(line) < 60:
            document.add_heading(line, level=2)

        else:
            document.add_paragraph(line)

    output = BytesIO()
    document.save(output)
    output.seek(0)

    return output.getvalue()
