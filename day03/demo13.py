import streamlit as st

with st.form("reg_form"):
    st.header("Registration Form")
    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    address = st.text_area("Address")
    age = st.slider("Age", min_value=18, max_value=60, value=24)
    submit_btn = st.form_submit_button("Sign Up")

if submit_btn:
    result = f"Name: {first_name} {last_name}, Age: {age}, Address: {address}"
    st.success(result)

