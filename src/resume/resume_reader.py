from io import BytesIO
from pypdf import PdfReader
from docx import Document


MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def extract_resume_text(uploaded_file):

    filename = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    if len(file_bytes) > MAX_FILE_SIZE:
        raise ValueError("Resume must be smaller than 10 MB.")

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))

        if reader.is_encrypted:
            raise ValueError("Please upload an unlocked PDF.")

        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif filename.endswith(".docx"):
        document = Document(BytesIO(file_bytes))

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        for table in document.tables:
            for row in table.rows:
                text += "\n" + " | ".join(
                    cell.text for cell in row.cells
                )

    else:
        raise ValueError("Only PDF and Word (.docx) files are supported.")

    if not text.strip():
        raise ValueError(
            "No readable text found. This may be a scanned PDF."
        )

    return text[:30000]
