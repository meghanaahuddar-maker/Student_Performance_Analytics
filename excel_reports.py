from openpyxl import Workbook
def generate_excel(data, filename):
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    ws.append([
        "ID",
        "Name",
        "Age",
        "Gender",
        "Mathematics",
        "Science",
        "Social Science",
        "Computer",
        "English",
        "Attendance"
    ])
    for student in data:
        ws.append([
            student[0],
            student[1],
            student[2],
            student[3],
            student[4],
            student[5],
            student[6],
            student[7],
            student[8],
            student[9]
        ])
    wb.save(filename)