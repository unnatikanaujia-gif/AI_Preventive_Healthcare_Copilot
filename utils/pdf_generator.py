from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor


def generate_pdf(
        filename,
        patient_name,
        results,
        score
):

    styles = getSampleStyleSheet()

    title = styles["Heading1"]
    title.alignment = TA_CENTER
    title.textColor = HexColor("#151B2D")

    heading = styles["Heading2"]

    normal = styles["BodyText"]

    pdf = SimpleDocTemplate(filename)

    story = []

    story.append(
        Paragraph(
            "AI Preventive Healthcare Report",
            title
        )
    )

    story.append(
        Paragraph(
            f"<b>Patient:</b> {patient_name}",
            normal
        )
    )

    story.append(
        Paragraph(
            f"<b>Health Score:</b> {score}/100",
            normal
        )
    )

    story.append(
        Paragraph(
            "<br/>",
            normal
        )
    )

    story.append(
        Paragraph(
            "Prediction Results",
            heading
        )
    )

    for disease,value in results.items():

        story.append(

            Paragraph(

                f"<b>{disease.title()}</b> : {value}",

                normal

            )

        )

    story.append(
        Paragraph(
            "<br/>",
            normal
        )
    )

    story.append(
        Paragraph(
            "Recommendations",
            heading
        )
    )

    story.append(
        Paragraph(
        """
Maintain healthy diet.<br/>
Exercise regularly.<br/>
Drink enough water.<br/>
Schedule routine medical checkups.
        """,
        normal
        )
    )

    pdf.build(story)