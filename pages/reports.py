import streamlit as st
import pandas as pd
from crud import get_students
from pdf_reports import generate_pdf
from excel_reports import generate_excel
import os

st.set_page_config(
    page_title="Reports",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Student Reports")
st.markdown("---")

students = get_students()

if len(students) == 0:

    st.warning("No student records found.")

else:

    data = []

    for student in students:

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

        data.append({

            "ID": student[0],
            "Name": student[1],
            "Age": student[2],
            "Gender": student[3],
            "Mathematics": student[4],
            "Science": student[5],
            "Social Science": student[6],
            "Computer": student[7],
            "English": student[8],
            "Attendance": student[9],
            "Percentage": percentage,
            "Grade": grade

        })

    df = pd.DataFrame(data)

    st.subheader("📋 Student Report Preview")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "👨‍🎓 Students",
            len(df)
        )

    with col2:

        st.metric(
            "📈 Average %",
            round(df["Percentage"].mean(),2)
        )

    with col3:

        st.metric(
            "🏆 Highest %",
            round(df["Percentage"].max(),2)
        )

    st.markdown("---")

    c1,c2,c3 = st.columns(3)

    #PDF

    with c1:
        if st.button("📄 Generate PDF"):
            generate_pdf(
                students,
                "Student_Report.pdf"
            )
            st.success("PDF Generated Successfully!")
        if os.path.exists("Student_Report.pdf"):
            with open(
                "Student_Report.pdf",
                "rb"
            ) as file:
                st.download_button(
                    "⬇ Download PDF",
                    file,
                    file_name="Student_Report.pdf",
                    mime="application/pdf"
                )

    #Excel
    with c2:
        if st.button("📊 Generate Excel"):
            generate_excel(
                students,
                "Student_Report.xlsx"
            )
            st.success("Excel Generated Successfully!")
        if os.path.exists("Student_Report.xlsx"):
            with open(
                "Student_Report.xlsx",
                "rb"
            ) as file:
                st.download_button(
                    "⬇ Download Excel",
                    file,
                    file_name="Student_Report.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

    #CSV 
    with c3:
        csv = df.to_csv(index=False)
        st.download_button(
            "⬇ Download CSV",
            csv,
            file_name="Student_Report.csv",
            mime="text/csv"
        )

st.markdown("---")
st.markdown(

"""
<div style='text-align:center;color:gray;'>
<h3>📄 Student Performance Analytics</h3>
AI Powered Reporting System
<br>
Developed by <b>Meghana Huddar</b>

</div>
""",
unsafe_allow_html=True
)