# 🎓 Student Performance Analytics System

## 📖 Project Description
The Student Performance Analytics System is an AI-powered web application developed using Python, Streamlit, SQLite, and Machine Learning. It helps educational institutions manage student records, analyze academic performance, predict student grades, and generate reports through an interactive dashboard.

## 🚀 Features

- 🔐 Admin Login & Student Login
- 👨‍🎓 Student Management (Add, Update, Delete)
- 🔍 Search Students
- 📊 Dashboard Analytics
- 📈 Subject-wise Performance Analysis
- 🥧 Grade Distribution
- 📅 Attendance Analysis
- 🤖 Machine Learning Grade Prediction
- 📂 Dataset Analyzer
- 📊 Model Comparison
- 📄 PDF Report Generation
- 📥 CSV/Excel Export
- 💬 AI Assistant
- 👤 Student Profile

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- NumPy
- Scikit-learn
- Plotly
- ReportLab
- OpenPyXL
- bcrypt

## 📁 Project Structure

## 📁 Project Structure

```
Student_Performance_Analytics/
│
├── app.py
├── main.py
├── auth.py
├── crud.py
├── database.py
├── excel_reports.py
├── pdf_reports.py
├── list_models.py
├── requirements.txt
├── README.md
├── .env
│
├── pages/
│   ├── login.py
│   ├── students.py
│   ├── dashboard.py
│   ├── prediction.py
│   ├── reports.py
│   ├── profile.py
│   ├── dataset_analyzer.py
│   ├── model_comparison.py
│   └── ai.assistant.py
│
├── ml/
│   ├── train_model.py
│   ├── predict.py
│   ├── model.pkl
│   └── ...
│
├── ai/
│   ├── chatbot.py
│   └── ...
│
├── static/
│   ├── logo.png
│   └── style.css
└── students.db
```

## ▶️ How to Run

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Initialize the database

```bash
python database.py
```

3. Run the application

```bash
streamlit run app.py
```

## 👤 User Roles

### Admin
- Manage Students
- View Dashboard
- Generate Reports
- Use AI Assistant

### Student
- Login
- View Own Profile
- View Own Marks
- Download Own Report

## 📌 Future Enhancements

- Email Notifications
- Student Photo Upload
- Cloud Database
- Parent Portal
- Performance Recommendation System

## 👩‍💻 Developer

**Meghana Huddar**

Python | Machine Learning | Data Science | AI
