from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
styles = getSampleStyleSheet()
def generate_pdf(data, filename):
    doc = SimpleDocTemplate(filename)
    elements = []
    title = Paragraph(
        "<b>Student Performance Analytics Report</b>",
        styles["Title"]
    )
    elements.append(title)
    table_data = [[
        "ID",
        "Name",
        "Mathematics",
        "Science",
        "Social Science",
        "Computer",
        "English",
        "Attendance"
    ]]
    for student in data:
        table_data.append([
            student[0],
            student[1],
            student[4],
            student[5],
            student[6],
            student[7],
            student[8],
            student[9]
        ])
    table = Table(table_data)
    table.setStyle(
        TableStyle([
            ("BACKGROUND",(0,0),(-1,0),colors.darkblue),
            ("TEXTCOLOR",(0,0),(-1,0),colors.white),
            ("GRID",(0,0),(-1,-1),1,colors.black),
            ("BACKGROUND",(0,1),(-1,-1),colors.beige),
            ("ALIGN",(0,0),(-1,-1),"CENTER"),
            ("BOTTOMPADDING",(0,0),(-1,0),12)
        ])
    )
    elements.append(table)
    doc.build(elements)