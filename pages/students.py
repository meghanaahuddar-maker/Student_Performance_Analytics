import streamlit as st
import pandas as pd

from crud import (
    add_student,
    get_students,
    update_student,
    delete_student,
    calculate_percentage,
    calculate_grade
)

st.set_page_config(
    page_title="Student Management",
    page_icon="🎓",
    layout="wide"
)
st.title("🎓 Student Management System")
st.markdown("---")

tab1, tab2 = st.tabs([
    "➕ Add Student",
    "👨‍🎓 View Students"
])

with tab1:
    st.subheader("➕ Add New Student")
    with st.form("student_form"):
        username = st.text_input("Username")
        password = st.text_input(
        "Password",
        type="password"
        )
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Student Name")
            age = st.number_input(
                "Age",
                15,
                40,
                18
            )
            gender = st.selectbox(
                "Gender",
                [
                    "Male",
                    "Female",
                    "Other"
                ]
            )
            attendance = st.slider(
                "Attendance (%)",
                0,
                100,
                80
            )

        with col2:
            mathematics = st.number_input(
                "Mathematics",
                0,
                100,
                0
            )

            science = st.number_input(
                "Science",
                0,
                100,
                0
            )

            social_science = st.number_input(
                "Social Science",
                0,
                100,
                0
            )

            computer = st.number_input(
                "Computer",
                0,
                100,
                0
            )

            english = st.number_input(
                "English",
                0,
                100,
                0
            )

        submitted = st.form_submit_button(
            "💾 Save Student"
        )

        if submitted:

            percentage = calculate_percentage(
                mathematics,
                science,
                social_science,
                computer,
                english
            )
            grade = calculate_grade(
                percentage
            )
            add_student(
                name,
                age,
                gender,
                mathematics,
                science,
                social_science,
                computer,
                english,
                attendance,
                username,
                password
            )

            st.success(
                "✅ Student Added Successfully!"
            )
            st.info(f"👤 Username : {username}")

            st.info("🔑 Password saved successfully.")

            st.info(
                f"Percentage : {percentage}%"
            )

            st.success(
                f"Grade : {grade}"
            )

# TAB 2 - VIEW STUDENTS
with tab2:
    st.subheader("👨‍🎓 Student Records")
    search = st.text_input(
        "🔍 Search Student by Name"
    )
    students = get_students()
    if len(students) == 0:
        st.warning("No students found.")
    else:
        data = []
        for student in students:
            student_id = student[0]
            name = student[1]
            age = student[2]
            gender = student[3]
            mathematics = student[4]
            science = student[5]
            social_science = student[6]
            computer = student[7]
            english = student[8]
            attendance = student[9]

            percentage = calculate_percentage(
                mathematics,
                science,
                social_science,
                computer,
                english
            )

            grade = calculate_grade(
                percentage
            )

            data.append({
                "ID": student_id,
                "Name": name,
                "Age": age,
                "Gender": gender,
                "Mathematics": mathematics,
                "Science": science,
                "Social Science": social_science,
                "Computer": computer,
                "English": english,
                "Attendance": attendance,
                "Percentage": percentage,
                "Grade": grade
            })
        df = pd.DataFrame(data)
        if search:
            df = df[
                df["Name"].str.contains(
                    search,
                    case=False
                )
            ]

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "👨‍🎓 Total Students",
                len(df)
            )

        with col2:
            st.metric(
                "📊 Average Percentage",
                round(
                    df["Percentage"].mean(),
                    2
                )
            )

        with col3:
            st.metric(
                "🏆 Highest Percentage",
                round(
                    df["Percentage"].max(),
                    2
                )
            )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# EDIT / DELETE STUDENT
st.markdown("---")
st.subheader("✏ Edit / 🗑 Delete Student")
students = get_students()
if len(students) > 0:
    student_dict = {
        f"{s[0]} - {s[1]}": s
        for s in students
    }
    selected = st.selectbox(
        "Select Student",
        list(student_dict.keys())
    )
    student = student_dict[selected]
    with st.form("edit_student_form"):
        name = st.text_input(
            "Student Name",
            value=student[1]
        )
        age = st.number_input(
            "Age",
            min_value=15,
            max_value=40,
            value=int(student[2])
        )
        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"],
            index=["Male", "Female", "Other"].index(student[3])
        )
        mathematics = st.number_input(
            "Mathematics",
            0.0,
            100.0,
            float(student[4])
        )
        science = st.number_input(
            "Science",
            0.0,
            100.0,
            float(student[5])
        )
        social_science = st.number_input(
            "Social Science",
            0.0,
            100.0,
            float(student[6])
        )
        computer = st.number_input(
            "Computer",
            0.0,
            100.0,
            float(student[7])
        )
        english = st.number_input(
            "English",
            0.0,
            100.0,
            float(student[8])
        )
        attendance = st.slider(
            "Attendance (%)",
            0,
            100,
            int(student[9])
        )

        col1, col2 = st.columns(2)
        with col1:
            update_btn = st.form_submit_button(
                "💾 Update Student"
            )

        with col2:
            delete_btn = st.form_submit_button(
                "🗑 Delete Student"
            )

        if update_btn:
            update_student(
                student[0],
                name,
                age,
                gender,
                mathematics,
                science,
                social_science,
                computer,
                english,
                attendance
            )
            st.success(
                "✅ Student Updated Successfully!"
            )
            st.rerun()
        if delete_btn:
            delete_student(student[0])
            st.success(
                "🗑 Student Deleted Successfully!"
            )
            st.rerun()

else:
    st.info("No students available.")

# EXPORT STUDENT DATA
st.markdown("---")
st.subheader("📥 Export Student Records")
students = get_students()
if len(students) > 0:
    export_data = []
    for student in students:
        percentage = calculate_percentage(
            student[4],
            student[5],
            student[6],
            student[7],
            student[8]
        )

        grade = calculate_grade(
            percentage
        )
        export_data.append({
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
    export_df = pd.DataFrame(export_data)
    csv = export_df.to_csv(index=False)
    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="students.csv",
        mime="text/csv"
    )
else:
    st.info("No data available to export.")

# FOOTER

st.markdown("---")
st.markdown(
    """
    <div style='text-align:center; color:gray;'>
    <h4>🎓 Student Performance Analytics System</h4>
    <p>Version 1.0</p>
    <p>Developed by <b>Meghana Huddar</b></p>
    </div>
    """,
    unsafe_allow_html=True
)