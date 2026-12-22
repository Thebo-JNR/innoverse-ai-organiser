"""Streamlit entry point. Run with: streamlit run app.py"""
import os
import re
import uuid
from datetime import date

import streamlit as st
from dotenv import load_dotenv

from src.ai import call_llm, parse_response
from src.organise import GROUPS, group_for, next_up
from src.storage import load_tasks, save_tasks


def plain(text: str) -> str:
    """Stop note text being read as Markdown."""
    return re.sub(r"([\\`*_{}\[\]<>()#+\-.!|~$:])", r"\\\1", " ".join(text.split()))


load_dotenv()
try:  # Streamlit Community Cloud keeps keys in st.secrets
    for name in ("GROQ_API_KEY", "GROQ_MODEL"):
        if name in st.secrets:
            os.environ[name] = st.secrets[name]
except FileNotFoundError:
    pass

st.title("AI Organiser")
tasks = load_tasks()

notes = st.text_area("Paste your messy notes", height=220)
if st.button("Process", type="primary") and notes.strip():
    try:
        with st.spinner("Reading your notes..."):
            result = parse_response(call_llm(notes), notes)
    except Exception as error:  # show API and parsing problems instead of crashing
        st.error(f"Could not process the notes: {error}")
    else:
        seen = {t["task"].lower() for t in tasks if not t["done"]}
        new = [{**item, "id": uuid.uuid4().hex, "done": False}
               for item in result["action_items"] if item["task"].lower() not in seen]
        tasks += new
        save_tasks(tasks)
        st.session_state.last = (result["summary"], len(new))

if "last" in st.session_state:
    summary, count = st.session_state.last
    st.subheader("Summary")
    st.write(plain(summary))
    st.caption(f"{count} new task(s) added.")

today = date.today()
top = next_up(tasks, today)
if top:
    st.success(f"**Do this next:** {plain(top['task'])}")

if not tasks:
    st.info("No tasks yet.")

for group in GROUPS:
    members = [t for t in tasks if group_for(t, today) == group]
    if not members:
        continue
    st.subheader(f"{group} ({len(members)})")
    for task in members:
        key = task["id"]
        left, right = st.columns([5, 1])
        label = plain(task["task"])
        done = left.checkbox(f"~~{label}~~" if task["done"] else label,
                             value=task["done"], key=f"done-{key}")
        due = task["due_date"] if task["due_date"] != "TBD" else task["due_text"]
        left.caption(f"{plain(task['owner'])} · due {plain(due)} · {task['priority']}")
        if done != task["done"]:
            task["done"] = done
            save_tasks(tasks)
            st.rerun()

        with right.popover("Edit"):
            owner = st.text_input("Owner", task["owner"], key=f"owner-{key}")
            current = None if task["due_date"] == "TBD" else date.fromisoformat(task["due_date"])
            new_date = st.date_input("Due date", current, key=f"date-{key}")
            if st.button("Save", key=f"save-{key}"):
                task["owner"] = owner.strip() or "TBD"
                task["due_date"] = new_date.isoformat() if new_date else "TBD"
                save_tasks(tasks)
                st.rerun()
            if st.button("Delete", key=f"delete-{key}"):
                save_tasks([t for t in tasks if t["id"] != key])
                st.rerun()
