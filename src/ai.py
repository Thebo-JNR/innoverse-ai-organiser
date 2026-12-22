"""LLM call and response parsing."""
import json
import os
import re
from datetime import date

from src.prompts import SYSTEM_PROMPT

PRIORITIES = ("high", "medium", "low")


def call_llm(notes: str) -> str:
    """Send notes to Groq (via the openai client) and return the raw reply."""
    from openai import OpenAI  # imported here so parsing can be tested without it

    key = os.getenv("GROQ_API_KEY")
    if not key:
        raise RuntimeError("GROQ_API_KEY is not set. Add it to your .env file.")
    client = OpenAI(api_key=key, base_url="https://api.groq.com/openai/v1", timeout=60)
    today = date.today().strftime("%A %Y-%m-%d")
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=0.2,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.format(today=today)},
            {"role": "user", "content": notes},
        ],
    )
    return response.choices[0].message.content or ""


def _text(value) -> str:
    text = str(value or "").strip()
    return "TBD" if text.lower() in ("", "tbd", "none", "null", "unknown") else text


def _iso_date(value) -> str:
    try:
        return date.fromisoformat(str(value)).isoformat()
    except ValueError:
        return "TBD"


def parse_response(raw: str, notes: str) -> dict:
    """Parse the reply and reject owners or deadlines that the notes don't support."""
    # Takes the outermost {...}, which skips code fences and chatty text.
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    try:
        data = json.loads(match.group()) if match else None
    except json.JSONDecodeError:
        data = None
    if not isinstance(data, dict):
        raise ValueError("The AI reply was not valid JSON. Please try again.")

    source = " ".join(notes.lower().split())
    items = data.get("action_items")
    tasks = []
    for item in items if isinstance(items, list) else []:
        if not isinstance(item, dict) or _text(item.get("task")) == "TBD":
            continue
        owner = _text(item.get("owner"))
        if owner != "Me" and not re.search(rf"\b{re.escape(owner.lower())}\b", source):
            owner = "TBD"
        due_text = _text(item.get("due_text"))
        if " ".join(due_text.lower().split()) not in source:
            due_text = "TBD"
        priority = str(item.get("priority", "")).lower()
        tasks.append({
            "task": _text(item.get("task")),
            "owner": owner,
            "due_text": due_text,
            "due_date": "TBD" if due_text == "TBD" else _iso_date(item.get("due_date")),
            "priority": priority if priority in PRIORITIES else "medium",
        })
    return {"summary": str(data.get("summary") or "No summary returned."),
            "action_items": tasks}
