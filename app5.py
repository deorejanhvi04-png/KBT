import streamlit as st


st.markdown("""
<style>

           .stButton>button 
              {
                background-color: #4CAF50;
                color: white;
                border-radius: 50%;
                }



</style>




""",unsafe_allow_html=True)


st.title("Hello, Streamlit!")

age =st.slider("select your age", 1, 100)
city =st.selectbox("select your city", ["New York", "Chicago", "Delhi", "Mumbai", "Pune"])

if st.button("Show details"):
    st.write(" Age is", age)
    st.write(" City is", city)