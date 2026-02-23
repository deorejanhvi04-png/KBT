import streamlit as st

st.title("Simple Chatbot")

Question = st.text_input("Ask me anything")
if st.button("Send"):
    st.write("You asked:", Question)
    st.write("chatbot is on process i will reply soon")