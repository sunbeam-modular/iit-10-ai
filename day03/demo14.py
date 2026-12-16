import streamlit as st

# Hardcoded credentials
USERNAME = "admin"
PASSWORD = "admin123"

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# Screen 1: Login
if not st.session_state.logged_in:

    st.title("Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if username == USERNAME and password == PASSWORD:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password")


# Screen 2: Dashboard
else:
    st.sidebar.title("Navigation")

    page = st.sidebar.radio(
        "Select Page",
        ["Dashboard", "Reports", "Settings"]
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    if page == "Dashboard":
        st.title("Dashboard")
        st.write("Welcome to Dashboard!")

    elif page == "Reports":
        st.title("Reports")
        st.write("Welcome to Reports!")

    elif page == "Settings":
        st.title("Settings")
        st.write("Welcome to Settings!")
