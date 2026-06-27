import streamlit as st
import requests

st.set_page_config(
    page_title="Local AI Chatbot",
    layout="centered"
)

st.title("🤖 Local AI Chatbot")
st.write("Powered by Ollama + Llama 3")

prompt = st.text_area("Ask something")

if st.button("Generate"):

    if prompt != "":

        response = requests.post(

            "http://127.0.0.1:8000/generate",

            json={
                "prompt": prompt
            }

        )

        answer = response.json()

        st.success(answer["response"])