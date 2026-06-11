from docx import Document

def extract_docx_text(docx_file):

    document = Document(docx_file)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text