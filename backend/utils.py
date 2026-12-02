from docx import Document
from pypdf import PdfReader


def extract_resume_text(filepath):

    # Word document
    if filepath.lower().endswith(".docx"):

        doc = Document(filepath)

        text = []

        for paragraph in doc.paragraphs:
            text.append(paragraph.text)

        return "\n".join(text)


    # PDF document
    elif filepath.lower().endswith(".pdf"):

        reader = PdfReader(filepath)

        text = []

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text.append(page_text)

        return "\n".join(text)


    # Unsupported file
    else:

        return ""