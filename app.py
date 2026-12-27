import os
import streamlit as st
from langchain_groq import ChatGroq

st.title("GenAI Chatbot")

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY not found. Add it in secrets.")
    st.stop()

question = st.text_input("Ask a question")

if st.button("Submit") and question.strip():
    try:
        llm = ChatGroq(model="openai/gpt-oss-120b")
        with st.spinner("Generating..."):
            response = llm.invoke(question)
        st.write(response.content)
    except Exception as e:
        st.error(f"Error: {e}")
