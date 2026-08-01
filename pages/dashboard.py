import streamlit as st
import pandas as pd
import plotly.express as px
from crud import get_students
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)
st.title("📊 Student Performance Analytics Dashboard")
st.markdown("---")
students = get_students()

# Dashboard Statistics

total_students = len(students)
if total_students > 0:
    percentages = []
    attendance_list = []
    math_avg = []
    science_avg = []
    social_avg = []
    computer_avg = []
    english_avg = []
    for s in students:
        mathematics = s[4]
        science = s[5]
        social_science = s[6]
        computer = s[7]
        english = s[8]
        attendance = s[9]
        percentage = (
            mathematics +
            science +
            social_science +
            computer +
            english
        ) / 5
        percentages.append(percentage)
        attendance_list.append(attendance)
        math_avg.append(mathematics)
        science_avg.append(science)
        social_avg.append(social_science)
        computer_avg.append(computer)
        english_avg.append(english)
    average_percentage = round(
        sum(percentages) / len(percentages),
        2
    )
    highest_percentage = round(
        max(percentages),
        2
    )
    average_attendance = round(
        sum(attendance_list) / len(attendance_list),
        2
    )
else:
    average_percentage = 0
    highest_percentage = 0
    average_attendance = 0
    math_avg = []
    science_avg = []
    social_avg = []
    computer_avg = []
    english_avg = []

# KPI Cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(
        "👨‍🎓 Total Students",
        total_students
    )

with col2:
    st.metric(
        "📈 Average %",
        average_percentage
    )

with col3:
    st.metric(
        "🏆 Highest %",
        highest_percentage
    )

with col4:
    st.metric(
        "📅 Attendance",
        f"{average_attendance}%"
    )
st.markdown("---")

# SUBJECT-WISE PERFORMANCE

if total_students > 0:
    subject_df = pd.DataFrame({
        "Subject": [
            "Mathematics",
            "Science",
            "Social Science",
            "Computer",
            "English"
        ],
        "Average Marks": [
            round(sum(math_avg)/len(math_avg),2),
            round(sum(science_avg)/len(science_avg),2),
            round(sum(social_avg)/len(social_avg),2),
            round(sum(computer_avg)/len(computer_avg),2),
            round(sum(english_avg)/len(english_avg),2)
        ]
    })
    st.subheader("📊 Subject-wise Average Marks")
    fig = px.bar(
        subject_df,
        x="Subject",
        y="Average Marks",
        text="Average Marks"
    )
    fig.update_layout(
        height=450
    )
    st.plotly_chart(
        fig,
        use_container_width=True
    )

# GRADE DISTRIBUTION
grades = []
for percentage in percentages:
    if percentage >= 90:
        grades.append("A+")
    elif percentage >= 80:
        grades.append("A")
    elif percentage >= 70:
        grades.append("B")
    elif percentage >= 60:
        grades.append("C")
    elif percentage >= 50:
        grades.append("D")
    else:
        grades.append("F")
st.subheader("🥧 Grade Distribution")
grade_df = pd.DataFrame({
    "Grade": grades
})
grade_count = grade_df["Grade"].value_counts()
pie_df = pd.DataFrame({
    "Grade": grade_count.index,
    "Students": grade_count.values
})
pie = px.pie(
    pie_df,
    values="Students",
    names="Grade"
)
st.plotly_chart(
    pie,
    use_container_width=True
)

# ATTENDANCE ANALYSIS

attendance_df = pd.DataFrame({
    "Student":
    [
        s[1]
        for s in students
    ],
    "Attendance":
    [
        s[9]
        for s in students
    ]
})
st.subheader("📈 Attendance Analysis")
attendance_chart = px.line(
    attendance_df,
    x="Student",
    y="Attendance",
    markers=True
)
st.plotly_chart(
    attendance_chart,
    use_container_width=True
)
st.markdown("---")

# TOP 5 STUDENTS
st.subheader("🏆 Top 5 Students")
top_students = []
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
    top_students.append({
        "ID": student[0],
        "Name": student[1],
        "Percentage": percentage
    })
top_df = pd.DataFrame(top_students)
if not top_df.empty:
    top_df = top_df.sort_values(
        by="Percentage",
        ascending=False
    ).head(5)
    st.dataframe(
        top_df,
        hide_index=True,
        use_container_width=True
    )
else:
    st.info("No student records available.")
st.markdown("---")

# RECENT STUDENTS

st.subheader("📋 Recently Added Students")
recent_students = []
for student in students:
    recent_students.append({
        "ID": student[0],
        "Name": student[1],
        "Gender": student[3],
        "Attendance": student[9]
    })
recent_df = pd.DataFrame(recent_students)
if not recent_df.empty:
    recent_df = recent_df.sort_values(
        by="ID",
        ascending=False
    ).head(5)
    st.dataframe(
        recent_df,
        hide_index=True,
        use_container_width=True
    )
st.markdown("---")

# QUICK INSIGHTS

st.subheader("💡 Performance Insights")
if total_students > 0:
    st.success(
        f"🎯 Total Students Enrolled: {total_students}"
    )
    st.info(
        f"📈 Overall Average Percentage: {average_percentage}%"
    )
    st.warning(
        f"🏆 Highest Percentage: {highest_percentage}%"
    )
    st.info(
        f"📅 Average Attendance: {average_attendance}%"
    )
    if average_percentage >= 80:
        st.success(
            "Excellent overall class performance! 🌟"
        )
    elif average_percentage >= 60:
        st.warning(
            "Class performance is good. Students can improve further."
        )
    else:
        st.error(
            "Class performance needs improvement."
        )
else:
    st.info("No student data available.")
st.markdown("---")

# SUBJECT SUMMARY
st.subheader("📚 Subject Performance Summary")
summary = pd.DataFrame({
    "Subject": [
        "Mathematics",
        "Science",
        "Social Science",
        "Computer",
        "English"
    ],
    "Average Marks": [
        round(sum(math_avg)/len(math_avg),2) if math_avg else 0,
        round(sum(science_avg)/len(science_avg),2) if science_avg else 0,
        round(sum(social_avg)/len(social_avg),2) if social_avg else 0,
        round(sum(computer_avg)/len(computer_avg),2) if computer_avg else 0,
        round(sum(english_avg)/len(english_avg),2) if english_avg else 0
    ]
})
st.dataframe(
    summary,
    hide_index=True,
    use_container_width=True
)
st.markdown("---")

# FOOTER

st.markdown(
"""
<div style='text-align:center;
padding:20px;
color:gray;'>
<h3>🎓 Student Performance Analytics System</h3>
<br>
Developed by <b>Meghana Huddar</b>
</div>
""",
unsafe_allow_html=True
)