import os
from langchain.chat_models import init_chat_model
import streamlit as st

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

st.title("Sunbeam ChatBot")
question = st.chat_input("Ask anything: ")
if question:
    with st.chat_message("user"):
        st.write(question)
    result = llm.stream(question)
    with st.chat_message("assistant"):
        answer_stream = (chunk.content for chunk in result)
        st.write_stream(answer_stream)
