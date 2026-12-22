# AI Organiser

Paste messy notes and get a short summary and a list of action items, kept in one place across all your notes.

**Live demo:** https://innoverse-ai-organiser-zr2jrrvkbux6p2tzkx2ccj.streamlit.app/

## Features
- Summary and action items with owner, due date and priority
- "TBD" when the notes give no owner or deadline
- Tasks grouped into Overdue, Today, Next 7 days, Later, Needs a date and Done
- "Do this next" picks one task: overdue or due today first, then by priority and date
- Tick off, edit or delete tasks

## How to run it (Windows PowerShell)
You need Python and a free API key from console.groq.com.

```powershell
git clone https://github.com/YOUR-USERNAME/innoverse-ai-organiser.git
cd innoverse-ai-organiser
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # then put your key in .env
streamlit run app.py
```

Tests: `python -m unittest discover tests`

Sample notes are in `samples/` and can be loaded with the buttons in the app: clear owners and dates, no owners or clear dates, and no tasks.

## Decisions and why
- **Python and Streamlit:** one language and little UI code, to fit the 6-8 hour target.
- **Groq with `openai/gpt-oss-120b`:** free tier, and it works with the OpenAI client.
- **JSON file for storage:** simple and survives a page refresh.
- **Checks in code, not only in the prompt:** an owner or deadline phrase that does not appear in the notes becomes "TBD".
- **Needs a date group:** vague tasks stay visible until you give them a date.
- **Style:** adapted from my Conference Management Tool project.

## How I used AI
I used Claude to write the code, prompt, tests, sample notes, styling and the first draft of this README.

TODO: what I reviewed, tested and changed.

## Where the AI got it wrong
TODO: what happened, how I noticed and what I did about it.

## What does not work yet
- The code checks that an owner or deadline phrase is in the notes, not that it belongs to that task.
- The model's conversion of phrases like "next Friday" into a date is not verified.
- Storage is for one user. On a hosted demo, all visitors share the task list and it can be wiped on restart.
- Only identical open task names are detected as duplicates.

## With more time
- User accounts and a database
- Better duplicate detection
- Questions and search over past notes
