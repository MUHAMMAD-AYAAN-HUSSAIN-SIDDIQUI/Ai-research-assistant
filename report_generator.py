
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from xml.sax.saxutils import escape


def generate_pdf(topic, content, filename="research_report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    story = [
        Paragraph("AI RESEARCH REPORT", styles["Title"]),
        Spacer(1, 0.3 * inch),
        Paragraph(escape(topic), styles["Heading1"]),
        Spacer(1, 0.2 * inch)
    ]

    for paragraph in content.split("\n"):
        if paragraph.strip():
            story.append(
                Paragraph(
                    escape(paragraph),
                    styles["BodyText"]
                )
            )
            story.append(Spacer(1, 8))

    doc.build(story)

    return filename
