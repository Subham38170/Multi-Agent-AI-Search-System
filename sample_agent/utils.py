from docx import Document
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from IPython.display import Markdown
from markdown import markdown
from bs4 import BeautifulSoup

def save_word(topic: str,report: str):

    doc = Document()
    doc.add_heading(topic,level=1)

    doc.add_paragraph(markdown_to_text(report))

    buffer= BytesIO()

    doc.save(buffer)

    return buffer.getvalue()


def save_pdf(topic: str,report: str):
    pdf_buffer = BytesIO()

    doc = SimpleDocTemplate(pdf_buffer)

    styles= getSampleStyleSheet()

    story = [
        Paragraph(f"<b>{topic}</b>", styles["Title"]),
        Paragraph(markdown_to_text(report).replace("\n", "<br/>"), styles["BodyText"])
    ]

    doc.build(story)

    return pdf_buffer.getvalue()


def markdown_to_text(md_text: str) -> str:
    html = markdown(md_text)

    soup = BeautifulSoup(html,'html.parser')
    return soup.get_text()