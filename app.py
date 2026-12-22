"""Streamlit entry point. Run with: streamlit run app.py"""
import streamlit as st
from dotenv import load_dotenv

from src.ai import call_llm, parse_response
from src.storage import load_tasks

load_dotenv()

st.title("AI Organiser")
notes = st.text_area("Paste your messy notes", height=250)

if st.button("Process") and notes.strip():
    try:
        result = parse_response(call_llm(notes))
        st.subheader("Summary")
        st.write(result["summary"])
        # TODO: add the new action items to storage
    except NotImplementedError as error:
        st.warning(str(error))

st.subheader("All tasks")
tasks = load_tasks()
if not tasks:
    st.info("No tasks yet.")
# TODO: show tasks, mark as done, and add your own way of organising them
