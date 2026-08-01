import streamlit as st
import pandas as pd
from crud import (
    get_dashboard_stats,
    get_top_students,
    get_students
)
# Login Protection

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.switch_page("pages/login.py")

# Allow both Admin and Student

if st.session_state.role not in ["admin", "student"]:
    st.error("⛔ Access Denied")
    st.stop()

# Logout Button

with st.sidebar:
    st.markdown("---")
    st.write(f"👋 Welcome, {st.session_state.username}")
    st.write(f"Role : {st.session_state.role.title()}")
    st.markdown("---")
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.session_state.username = ""
        st.session_state.clear()
        st.rerun()

# Page Configuration

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS

try:
    with open("static/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
except:
    pass


# Header

col1, col2 = st.columns([1,5])
with col1:
    st.image(
        "static/logo.png",
        width=150
    )
with col2:
    st.title("🎓 Student Performance Analytics System")
    st.write(
        "### AI Powered Academic Performance Management"
    )
st.divider()

# About Project

st.info("""
Welcome to the **Student Performance Analytics System**.

This application helps educational institutions manage student records,
analyze academic performance, predict grades using Machine Learning,
generate reports and provide AI-based academic support.
""")

# Dashboard Statistics

stats = get_dashboard_stats()
c1, c2, c3, c4 = st.columns(4)
c1.metric(
    "👨‍🎓 Students",
    stats["total_students"]
)

c2.metric(
    "📈 Average %",
    stats["average_percentage"]
)

c3.metric(
    "🏆 Highest %",
    stats["highest_percentage"]
)

c4.metric(
    "📅 Attendance",
    f"{stats['average_attendance']}%"
)

st.divider()
st.subheader("📊 Subject-wise Average Performance")
students = get_students()
if students:
    data = []
    for student in students:
        data.append({
            "Mathematics": student[4],
            "Science": student[5],
            "Social Science": student[6],
            "Computer": student[7],
            "English": student[8]
        })
    df = pd.DataFrame(data)
    averages = pd.DataFrame({
        "Subject": [
            "Mathematics",
            "Science",
            "Social Science",
            "Computer",
            "English"
        ],
        "Average Marks": [
            round(df["Mathematics"].mean(), 2),
            round(df["Science"].mean(), 2),
            round(df["Social Science"].mean(), 2),
            round(df["Computer"].mean(), 2),
            round(df["English"].mean(), 2)
        ]
    })
    st.bar_chart(
        averages.set_index("Subject")
    )
else:
    st.warning("No student data available.")
st.divider()
st.subheader("🏆 Top 5 Performers")
top_students = get_top_students()
if top_students:
    top_df = pd.DataFrame(
        top_students,
        columns=[
            "ID",
            "Name",
            "Percentage"
        ]
    )
    top_df.index = range(1, len(top_df)+1)
    st.dataframe(
        top_df,
        use_container_width=True
    )
else:
    st.info("No student records available.")
st.divider()

st.subheader("🚀 System Features")
c1, c2, c3 = st.columns(3)
with c1:
    st.success("👨‍🎓 Student Management")
    st.write("""
    ✔ Add Students
    ✔ Update Students
    ✔ Delete Students
    ✔ Search Students
    """)

with c2:
    st.success("📊 Analytics")
    st.write("""
    ✔ Dashboard
    ✔ Charts
    ✔ Statistics
    ✔ Top Performers
    """)

with c3:
    st.success("🤖 Artificial Intelligence")
    st.write("""
    ✔ Grade Prediction
    ✔ AI Chatbot
    ✔ Performance Analysis
    ✔ Smart Recommendations
    """)
    
st.divider()
st.subheader("💻 Technologies Used")
t1, t2, t3 = st.columns(3)
with t1:
    st.info("""
    🐍 Python
    🎨 Streamlit
    🗄 SQLite
    """)

with t2:
    st.info("""
    🤖 Machine Learning
    📊 Pandas
    📈 Plotly
    """)

with t3:
    st.info("""
    📄 ReportLab
    📗 OpenPyXL
    🔐 Bcrypt
    """)
    
st.divider()
st.subheader("🤖 AI Capabilities")
st.write("""
This system uses Artificial Intelligence to help educators and students make better academic decisions.
""")

col1, col2 = st.columns(2)
with col1:
    st.success("🎯 Grade Prediction")
    st.success("📈 Performance Analysis")
    st.success("📚 Study Recommendations")

with col2:
    st.success("💬 AI Chatbot")
    st.success("📄 Smart Reports")
    st.success("📊 Analytics Dashboard")
st.divider()

st.subheader("📄 Reports")
st.write("""
Generate professional reports from the Reports page.
""")
c1, c2 = st.columns(2)

with c1:
    st.success("📕 PDF Report")

with c2:
    st.success("📗 Excel Report")

st.divider()
st.subheader("💡 Quick Tips")

st.info("""
• Add students from the Students page.
• View analytics in the Dashboard.
• Predict grades using AI Prediction.
• Download reports in PDF or Excel format.
• Ask questions using the AI Chatbot.
""")
st.divider()

st.subheader("🖥️ System Status")
status1, status2, status3, status4 = st.columns(4)

status1.success("🟢 Database Connected")
status2.success("🤖 AI Model Ready")
status3.success("📄 Reports Enabled")
status4.success("🔐 Authentication Active")

st.divider()
st.subheader("📌 Project Information")
project_info = {
    "Project Name": "Student Performance Analytics System",
    "Technology": "Python, Streamlit, SQLite, Machine Learning",
    "Database": "SQLite",
    "AI": "Machine Learning Grade Prediction",
    "Reports": "PDF & Excel"
}

for key, value in project_info.items():
    st.write(f"**{key}:** {value}")

st.divider()
st.subheader("📖 How to Use")
st.markdown("""
1. 👨‍🎓 Add student records from **Students** page.
2. 📊 View analytics in **Dashboard**.
3. 🤖 Predict grades in **Prediction** page.
4. 📄 Download reports from **Reports** page.
5. 💬 Ask questions using **AI Chatbot**.
6. 👤 View student information in **Profile** page.
""")

st.divider()
st.markdown(
"""
<div style='text-align:center; padding:20px;'>
<h3>🎓 Student Performance Analytics System</h3>
<p>
AI Powered Academic Performance Management
</p>
<p>
Built using ❤️ Python • Streamlit • SQLite • Machine Learning
</p>
</div>
""",
unsafe_allow_html=True
)