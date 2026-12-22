"""Streamlit entry point. Run with: streamlit run app.py"""
import os
import re
import uuid
from datetime import date
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from src.ai import call_llm, parse_response
from src.organise import GROUPS, group_for, next_up
from src.storage import load_tasks, save_tasks


def plain(text: str) -> str:
    """Stop note text being read as Markdown."""
    return re.sub(r"([\\`*_{}\[\]<>()#+\-.!|~$:])", r"\\\1", " ".join(text.split()))


st.set_page_config(page_title="AI Organiser", page_icon="🗂️")
load_dotenv()
try:  # Streamlit Community Cloud keeps keys in st.secrets
    for name in ("GROQ_API_KEY", "GROQ_MODEL"):
        if name in st.secrets:
            os.environ[name] = st.secrets[name]
except FileNotFoundError:
    pass

SAMPLES = {
    "Clear meeting": "1_clear_meeting.txt",
    "No owners": "2_voice_note_no_owners.txt",
    "No tasks": "3_no_tasks.txt",
}
COLOURS = {"high": "red", "medium": "orange", "low": "green"}


def load_sample(filename: str) -> None:
    path = Path(__file__).parent / "samples" / filename
    st.session_state.notes = path.read_text(encoding="utf-8")


def show_task(task: dict) -> None:
    key = task["id"]
    with st.container(border=True):
        left, right = st.columns([5, 1])
        label = plain(task["task"])
        done = left.checkbox(f"~~{label}~~" if task["done"] else f"**{label}**",
                             value=task["done"], key=f"done-{key}")
        due = task["due_date"]
        due = task["due_text"] if due == "TBD" else f"{date.fromisoformat(due):%a %d %b %Y}"
        left.badge(f"{task['priority'].title()} priority", color=COLOURS[task["priority"]])
        left.caption(f"👤 {plain(task['owner'])}  ·  📅 {plain(due)}")
        if done != task["done"]:
            task["done"] = done
            save_tasks(tasks)
            st.rerun()

        with right.popover("Edit"):
            owner = st.text_input("Owner", task["owner"], key=f"owner-{key}")
            current = None if task["due_date"] == "TBD" else date.fromisoformat(task["due_date"])
            new_date = st.date_input("Due date", current, key=f"date-{key}")
            if st.button("Save", key=f"save-{key}", type="primary"):
                task["owner"] = owner.strip() or "TBD"
                task["due_date"] = new_date.isoformat() if new_date else "TBD"
                save_tasks(tasks)
                st.rerun()
            if st.button("Delete", key=f"delete-{key}"):
                save_tasks([t for t in tasks if t["id"] != key])
                st.rerun()


st.title("🗂️ AI Organiser")
st.caption("Paste messy notes. Get a summary and a clear list of what to do.")
tasks = load_tasks()
today = date.today()
overview = st.container()  # filled last, so it includes newly added tasks
add_tab, tasks_tab = st.tabs(["📝 Add notes", "✅ My tasks"])

with add_tab:
    st.caption("Try an example:")
    for column, (name, filename) in zip(st.columns(len(SAMPLES)), SAMPLES.items()):
        column.button(name, on_click=load_sample, args=(filename,), use_container_width=True)
    notes = st.text_area("Your notes", key="notes", height=220,
                         placeholder="Meeting notes, a voice-note transcript...")
    if st.button("Process notes", type="primary", use_container_width=True):
        if not notes.strip():
            st.warning("Paste some notes first.")
        else:
            try:
                with st.spinner("Reading your notes..."):
                    result = parse_response(call_llm(notes), notes)
            except Exception as error:  # show problems instead of crashing
                st.error(f"Could not process the notes: {error}")
            else:
                seen = {t["task"].lower() for t in tasks if not t["done"]}
                new = [{**item, "id": uuid.uuid4().hex, "done": False}
                       for item in result["action_items"]
                       if item["task"].lower() not in seen]
                tasks += new
                save_tasks(tasks)
                st.session_state.last = (result["summary"], len(new))
    if "last" in st.session_state:
        summary, count = st.session_state.last
        with st.container(border=True):
            st.markdown("**Summary**")
            st.write(plain(summary))
            st.caption(f"{count} new task(s) added. See them under My tasks.")

with tasks_tab:
    if not tasks:
        st.info("No tasks yet. Add some notes to get started.")
    for group in GROUPS:
        members = [t for t in tasks if group_for(t, today) == group]
        if members:
            with st.expander(f"{group} ({len(members)})", expanded=group != "Done"):
                for task in members:
                    show_task(task)

with overview:
    open_tasks = [t for t in tasks if not t["done"]]
    groups = [group_for(t, today) for t in open_tasks]
    first, second, third = st.columns(3)
    first.metric("Open", len(open_tasks), border=True)
    second.metric("Overdue", groups.count("Overdue"), border=True)
    third.metric("Need a date", groups.count("Needs a date"), border=True)
    top = next_up(tasks, today)
    if top:
        st.info(f"**Do this next:** {plain(top['task'])}", icon="👉")
