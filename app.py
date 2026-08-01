import streamlit as st
from database import create_tables
from auth import create_default_admin

create_tables()
create_default_admin()

# Session State Initialization

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "role" not in st.session_state:
    st.session_state.role = ""
if "username" not in st.session_state:
    st.session_state.username = ""

# Login Screen

if not st.session_state.logged_in:
    login_page = st.Page(
        "pages/login.py",
        title="Login",
        icon="🔐",
        default=True
    )
    pg = st.navigation([login_page])

# Admin Navigation

elif st.session_state.role == "admin":
    pg = st.navigation({
        "Home":[
        st.Page(
        "main.py",
        title="Home",
        icon="🏠",
        default=True
        )
        ],

        "Management":[
            st.Page("pages/students.py", title="Students", icon="🎓"),
            st.Page("pages/dashboard.py", title="Dashboard", icon="📊")
        ],

        "Analytics":[
            st.Page("pages/prediction.py", title="Prediction", icon="🤖"),
            st.Page("pages/model_comparison.py", title="Models", icon="📈"),
            st.Page("pages/dataset_analyzer.py", title="Dataset", icon="📂")
        ],

        "Reports":[
            st.Page("pages/reports.py", title="Reports", icon="📄")
        ],

        "AI":[
            st.Page("pages/ai.assistant.py", title="AI Assistant", icon="💬")
        ]

    })

# Student Navigation

else:
    pg = st.navigation({
        "Home":[
        st.Page(
        "main.py",
        title="Home",
        icon="🏠",
        default=True
        )
        ],

        "Student":[
        st.Page("pages/profile.py", title="My Profile", icon="👤"),
        st.Page("pages/prediction.py", title="Prediction", icon="🤖"),
        st.Page("pages/ai.assistant.py", title="AI Assistant", icon="💬")
        ]
    })
pg.run()