import streamlit as st
from chatbot import get_response

st.set_page_config(page_title="AI Home Remedy Chatbot")

st.title("🌿 AI Home Remedy Chatbot")

st.write("Enter your symptom below.")

user_input = st.text_input("Enter Symptom")

if st.button("Get Remedy"):

    if user_input:
        response = get_response(user_input)
        st.success(response)
    else:
        st.warning("Please enter a symptom.")