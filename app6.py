import streamlit as st

st.title("Simple Form")

with st.form("my_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    contact_no = st.text_input("Contact Number")
    city = st.text_input("City")
    degree = st.text_input("Degree")
    age =st.slider("select your age", 1, 100)
    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"Hello {name}! Email: {email}, Contact: {contact_no}, City: {city}, Degree: {degree}, Age: {age}")
