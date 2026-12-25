import streamlit as st
st.title("Welcome to Streamlit")
st.write("Hello My First Web Application")
name=st.text_input("Your Name")
st.success(f"Hello Welcome :{name} ")
st.balloons()