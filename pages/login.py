import streamlit as st
from auth import login, student_login

st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)
st.title("🎓 Student Performance Analytics")
st.markdown("### Login to continue")
role = st.radio(
    "Login As",
    ["Admin", "Student"],
    horizontal=True
)
username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("🔑 Login", use_container_width=True):
    if username.strip() == "" or password.strip() == "":
        st.error("Please enter both username and password.")
        st.stop()
    if role == "Admin":
        if login(username, password):
            st.session_state.logged_in = True
            st.session_state.role = "admin"
            st.session_state.username = username
            st.success("Admin Login Successful")
            st.write("Logged In:", st.session_state.logged_in)
            st.write("Role:", st.session_state.role)
            st.write("Username:", st.session_state.username)
            st.rerun()
        else:
            st.error("Invalid Admin username or password.")

    else:
        if student_login(username, password):
            st.session_state.logged_in = True
            st.session_state.role = "student"
            st.session_state.username = username
            st.success("Student Login Successful")
            st.rerun()
        else:
            st.error("Invalid Student username or password.")