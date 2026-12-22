# AI Organiser

Paste messy notes and get a short summary and a list of action items, kept in one place across all your notes.

🔗 **Live demo:** https://innoverse-ai-organiser-zr2jrrvkbux6p2tzkx2ccj.streamlit.app/

## ✨ Features
- **Smart Extraction:** Returns a summary and action items with an owner, due date, and priority.
- **Strict "TBD" Fallback:** Explicitly outputs "TBD" when the notes provide no owner or deadline, preventing AI hallucination.
- **Intelligent Grouping:** Tasks are automatically grouped into *Overdue, Today, Next 7 days, Later, Needs a date,* and *Done*.
- **"Do this next":** A smart recommendation engine that picks one task: prioritizing overdue or due-today items first, then sorting by priority and date.
- **Full Task Management:** Tick off, edit, or delete tasks easily.

## 🚀 How to run it (Windows PowerShell)
You need Python installed and a free API key from [console.groq.com](https://console.groq.com).

```powershell
git clone https://github.com/Thebo-JNR/innoverse-ai-organiser.git
cd innoverse-ai-organiser
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # Open .env and paste your GROQ_API_KEY
streamlit run app.py
