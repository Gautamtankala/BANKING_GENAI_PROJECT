import streamlit as st
import requests

st.set_page_config(
    page_title="Banking AI Assistant"
)

st.title("🏦 Banking AI Assistant")

question = st.text_input(
    "Ask Your Banking Question"
)

if st.button("Submit"):

    response = requests.post(
        "http://127.0.0.1:8000/ask",
        json={
            "question": question
        }
    )

    st.success(
        response.json()["answer"]
    )