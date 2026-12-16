import streamlit as st

def show_home_page():
    st.header("Home")
    st.write("Welcome to Sunbeam! We teach CDAC, MKCL, and Industrial training programs.")

def show_about_us():
    st.header("About Us")
    st.write("Sunbeam is in IT Training since 1998.")

def show_services():
    st.header("Services")
    st.write("We provide following services.")
    st.write("1. Training")
    st.write("2. Corporate Trainings")
    st.write("3. Software Development")

def show_contact_us():
    st.header("Contact Us")
    st.write("Hinjewadi: Contact - 9876543210")
    st.write("Marketyard: Contact - 02024260308")
    st.write("Karad: Contact - 1234567890")

curpage = "Home"
with st.sidebar:
    if st.button("Home"):
        curpage = "Home"
    if st.button("About Us"):
        curpage = "About Us"
    if st.button("Services"):
        curpage = "Services"
    if st.button("Contact Us"):
        curpage = "Contact Us"

st.title("Sunbeam Infotech")

if curpage == "Home":
    show_home_page()
elif curpage == "About Us":
    show_about_us()
elif curpage == "Services":
    show_services()
elif curpage == "Contact Us":
    show_contact_us()

