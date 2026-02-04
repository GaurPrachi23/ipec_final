import streamlit as st
st.title("basic calculator")
num1 = st.number_input("enter first number")
num2 = st.number_input("enter second number")
operations = st.selectbox("select your operator",["add", "subtract", "multiplication", "division"])
if st.button("submit"):
    if operations =="add":
        result = st.write(num1+num2)
    elif operations =="subtract":
        result = st.write(num1-num2)
    elif operations =="multiplication":
        result = st.write(num1*num2)
    else:
        result = st.write(num1/num2)

