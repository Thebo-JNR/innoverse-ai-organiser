# AI Organiser

Paste messy notes and get a short summary and a list of action items, kept in one place across all your notes.

🔗 Live demo: https://innoverse-ai-organiser-zr2jrrvkbux6p2tzkx2ccj.streamlit.app/ (shared single-user demo state; tasks can reset on server restart)

## ✨ Features
- **Smart Extraction:** Returns a summary and action items with an owner, due date, and priority.
- **Strict "TBD" Fallback:** Explicitly outputs `"TBD"` when the notes provide no owner or deadline, reducing AI hallucination.
- **Intelligent Grouping:** Tasks are automatically grouped into **Overdue**, **Today**, **Next 7 days**, **Later**, **Needs a date** (where `"TBD"` items stay visible until scheduled), and **Done**.
- **"Do this next":** A recommendation engine that picks one task—prioritizing overdue or due-today items first, then sorting by priority and date.
- **Full Task Management:** Tick off, edit, or delete tasks easily.

## 🚀 How to run it (Windows PowerShell)
Requires Python and a free API key from [console.groq.com](https://console.groq.com).

```powershell
git clone [https://github.com/Thebo-JNR/innoverse-ai-organiser.git](https://github.com/Thebo-JNR/innoverse-ai-organiser.git)
cd innoverse-ai-organiser
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # Open .env and paste your GROQ_API_KEY
streamlit run app.py
```

Optional tests:

```powershell
python -m unittest discover tests
```

Sample notes live in `samples/` and can be loaded via buttons in the app to cover three cases: clear owners/dates, missing owners or dates, and informational text with no tasks.

## 🧠 Decisions and why
- **Python and Streamlit:** Single stack and minimal UI boilerplate to ship an interactive app within a 6–8 hour target.
- **Groq with `openai/gpt-oss-120b`:** Free-tier access with standard OpenAI SDK compatibility.
- **JSON file storage:** Simple persistence across refreshes without local DB setup.
- **Defensive programming:** Python-side checks override extracted owners or deadline phrases that do not appear in the source notes to `"TBD"`.
- **"Needs a date" group:** Keeps unscheduled tasks visible instead of dropping them.
- **Styling:** Adapted from my previous Conference Management Tool project.

## 🤖 How I used AI
I used Claude to draft the initial Streamlit boilerplate, unit tests, sample notes, and first README draft. I manually reviewed, tested, and refactored the core logic—especially the "Do this next" prioritization and date-grouping rules—to match the product requirements and edge cases.

## ⚠️ Where the AI got it wrong (and how I fixed it)
During testing with `sample2_voice_note.txt` (e.g., *"we should look into the budget soon"*), the model invented an owner (`"Manager"`) and deadline (`"Next week"`).

1. **Prompt engineering:** Added an explicit rule requiring `"TBD"` when an owner or due date is not stated.
2. **Code-level validation:** Verified extracted owner/date strings against the original input text and forced overrides to `"TBD"` when ungrounded.

## 🛑 What does not work yet (Known Limitations)
- String-presence checks do not verify semantic attribution in complex multi-person sentences.
- Relative date phrases (e.g., *"next Friday"*) are not programmatically verified against a calendar.
- Single-user storage: the hosted Streamlit demo shares one task list across visitors and can reset on restart.
- Duplicate detection only catches exact title matches.

## 🚀 With more time
- **Database & auth:** SQLite or Supabase for persistent, multi-user storage.
- **Semantic deduplication:** Embeddings to merge differently worded duplicates.
- **Search / RAG:** Natural-language Q&A across historical notes.
