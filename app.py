import streamlit as st
from sales import sales_dashboard
from profile import profile_dashboard
from feedback import feedback_dashboard
from images import image_dashboard

st.set_page_config(page_title="College Management & Analytics Dashboard",
                   page_icon="🎓", layout="wide")

# Demo credentials adapted from the supplied user.password.py.
USERS = {
    "1CS101": {"password": "1234", "department": "CSE"},
    "1CS102": {"password": "4321", "department": "CSE"},
    
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "department" not in st.session_state:
    st.session_state.department = ""

def login_page():
    st.title("🎓 College Management & Analytics Dashboard")
    st.subheader("Student Login Portal")
    st.write("Sign in to access the college dashboard.")
    with st.form("login_form"):
        username = st.text_input("Enter USN")
        password = st.text_input("Enter Password", type="password")
        submitted = st.form_submit_button("Login", use_container_width=True)
    if submitted:
        user = USERS.get(username.strip())
        if user and password == user["password"]:
            st.session_state.logged_in = True
            st.session_state.username = username.strip()
            st.session_state.department = user["department"]
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid USN or password.")

if not st.session_state.logged_in:
    login_page()
else:
    st.sidebar.title("🎓 College Dashboard")
    st.sidebar.success(f"Logged in: {st.session_state.username}")
    page = st.sidebar.radio(
        "Navigate",
        ["Sales Analysis", "Student Profile", "Student Feedback", "Image Upload"]
    )
    if st.sidebar.button("Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.department = ""
        st.rerun()

    st.title("College Management & Analytics Dashboard")
    st.caption("A five-module interactive platform built with Python and Streamlit.")
    if page == "Sales Analysis":
        sales_dashboard()
    elif page == "Student Profile":
        profile_dashboard()
    elif page == "Student Feedback":
        feedback_dashboard()
    elif page == "Image Upload":
        image_dashboard()
