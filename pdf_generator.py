from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(
    study_hours,
    attendance,
    previous_marks,
    assignments,
    prediction,
    filename="student_report.pdf"
):
    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Student Performance Prediction Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"Study Hours: {study_hours}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Attendance: {attendance}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Previous Marks: {previous_marks}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Assignments: {assignments}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Predicted Final Marks: {prediction:.2f}",
            styles["Heading2"]
        )
    )

    doc.build(content)

    return filename