import streamlit as st

st.title("Hello, Streamlit!")

age =st.slider("select your age", 1, 100)
city =st.selectbox("select your city", ["New York", "Chicago", "Delhi", "Mumbai", "Pune"])

if st.button("Show details"):
    st.write(" Age is", age)
    st.write(" City is", city)