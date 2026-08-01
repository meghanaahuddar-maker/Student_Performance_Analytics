import streamlit as st
import pandas as pd
from crud import get_student_by_username, calculate_percentage, calculate_grade
from pdf_reports import generate_pdf
import os

st.set_page_config(
    page_title="Student Profile",
    page_icon="👤",
    layout="wide"
)

st.title("👤 Student Profile")
st.markdown("---")

student = get_student_by_username(
    st.session_state.username
)

if student is None:
    st.error("Student not found.")
    st.stop()

percentage = round(
    (
        student[4] +
        student[5] +
        student[6] +
        student[7] +
        student[8]
    ) / 5,
    2
)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

st.markdown("---")

col1, col2 = st.columns([1,2])

with col1:

    st.image(
        "https://ui-avatars.com/api/?name=" + student[1].replace(" ","+"),
        width=180
    )

with col2:

    st.subheader(student[1])

    st.write(f"**Student ID:** {student[0]}")
    st.write(f"**Age:** {student[2]}")
    st.write(f"**Gender:** {student[3]}")
    st.write(f"**Attendance:** {student[9]}%")
    st.write(f"**Percentage:** {percentage}%")
    st.write(f"**Grade:** {grade}")

st.markdown("---")

st.subheader("📚 Subject Marks")

marks = pd.DataFrame({
    "Subject":[
        "Mathematics",
        "Science",
        "Social Science",
        "Computer",
        "English"
    ],
    "Marks":[
        student[4],
        student[5],
        student[6],
        student[7],
        student[8]
    ]
})

st.dataframe(
    marks,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

st.subheader("🎯 Performance")

if percentage >= 90:
    st.success("Outstanding Performance 🌟")
elif percentage >= 80:
    st.success("Excellent Performance 🎉")
elif percentage >= 70:
    st.info("Good Performance 👍")
elif percentage >= 60:
    st.warning("Average Performance")
else:
    st.error("Needs Improvement")

st.markdown("---")

st.subheader("📄 Download My Report")

if st.button("📥 Generate PDF Report"):

    report_data = [[
        student[0],  # ID
        student[1],  # Name
        student[4],  # Mathematics
        student[5],  # Science
        student[6],  # Social Science
        student[7],  # Computer
        student[8],  # English
        student[9]   # Attendance
    ]]

    filename = f"{student[1]}_Report.pdf"

    generate_pdf(report_data, filename)

    with open(filename, "rb") as pdf_file:
        st.download_button(
            label="📄 Download PDF",
            data=pdf_file,
            file_name=filename,
            mime="application/pdf"
        )

