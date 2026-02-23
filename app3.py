import streamlit as st

st.title("Basic Calculator")

num1 = st.number_input("Enter first number", step=1)
num2 = st.number_input("Enter second number", step=1)

Operation =st.selectbox("choose operation", ["Addition", "Subtraction", "Multiplication", "Division"])

if st.button("Calculate"):
    if Operation == "Addition":
        st.write(int(num1+num2))

    elif Operation == "Subtraction":
        st.write(int(num1-num2))
    
    elif Operation == "Multiplication":
        st.write(int(num1*num2))

    elif Operation == "Division":
        if num2 != 0:
            st.write(int(num1/num2))
        else:
            st.write("Cannot divide by zero")