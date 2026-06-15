from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(article, score):

    pdf_file = "report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("LangGraph Research Report", styles["Title"])
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(f"Quality Score: {score}", styles["Heading2"])
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(article, styles["BodyText"])
    )

    doc.build(content)

    return pdf_file