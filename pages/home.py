import streamlit as st
from crud import get_students
st.set_page_config(
    page_title="Home",
    page_icon="🏠",
    layout="wide"
)
st.title("🏠 Student Performance Analytics System")
st.markdown("### AI-Powered Academic Performance Management")
st.markdown("---")
students = get_students()
total_students = len(students)
if total_students > 0:
    total_attendance = sum(student[9] for student in students)
    average_attendance = round(
        total_attendance / total_students,
        2
    )
    percentages = []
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
        percentages.append(percentage)
    average_percentage = round(
        sum(percentages) / total_students,
        2
    )
else:
    average_percentage = 0
    average_attendance = 0
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("👨‍🎓 Total Students", total_students)
with col2:
    st.metric("📈 Average Percentage", average_percentage)
with col3:
    st.metric("📅 Average Attendance", f"{average_attendance}%")
st.markdown("---")
st.subheader("🚀 Features")
c1, c2 = st.columns(2)
with c1:
    st.success("✅ Student Management")
    st.success("✅ Dashboard Analytics")
    st.success("✅ AI Performance Prediction")
    st.success("✅ AI Chatbot")
with c2:
    st.success("✅ PDF Reports")
    st.success("✅ Excel Reports")
    st.success("✅ Profile")
    st.success("✅ Settings")
st.markdown("---")
st.subheader("📌 About the Project")
st.info("""
Student Performance Analytics System is an AI-powered web application
developed using Python, Streamlit, SQLite and Machine Learning.

It helps institutions manage student records, analyze academic performance,
predict grades using AI, generate reports and provide academic insights.
""")

st.markdown("---")
st.success("🎉 Welcome to your AI-Powered Student Performance Analytics System!")