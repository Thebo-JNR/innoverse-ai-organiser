# Innoverse AI Organiser

Turns messy notes into a summary and action items. Paste notes, get a summary and tasks, grouped by when they are due, with one "Do this next" pick.
**Status: not yet tested against the live model.**

## How to run it (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # then add your Groq API key
streamlit run app.py
```

## Decisions made and why
- Python and Streamlit: one language and little UI code, to fit 6-8 hours.
- Groq with `openai/gpt-oss-120b`: free tier, OpenAI-compatible client.
- JSON file storage: simple and survives refreshes. Single user only; on a cloud host it is shared and can be wiped.
- Owners and deadline wording are checked against the notes in code, not only in the prompt.

Tests: `python -m unittest discover tests`

## How I used AI to build it
Claude wrote the first version of the code, prompt, tests and sample notes.
_TODO: what I reviewed, tested and changed._

## Where the AI got it wrong
_TODO: a real example from testing, and what I did about it._

## What I would improve with more time
- A database with user accounts.
- Smarter duplicate detection (only identical task text is skipped now).
- Questions and search over past notes.
