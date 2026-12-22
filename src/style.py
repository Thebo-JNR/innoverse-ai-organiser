"""Look and feel: CSS and the few pieces of custom HTML."""
from html import escape

import streamlit as st

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
.stApp, .stApp :is(h1,h2,h3,p,label,button,textarea,input) {font-family:'Inter',sans-serif;}
.stApp {background:#f7f8fc;}
.hero {background:radial-gradient(circle at 90% 0%,#2b2880,transparent 55%),#07132f;
  border-radius:20px; padding:40px 32px; color:#c9cde0;}
.eyebrow {color:#b3a9ff; font-size:12px; font-weight:800; letter-spacing:.12em;}
.hero h1 {color:#fff; font-size:2.4rem; font-weight:800; line-height:1.15; padding:12px 0;
  letter-spacing:-.03em;}
.hero h1 span {color:#7b68ff;}
.next {background:#07132f; color:#fff; border-radius:14px; padding:18px 22px; font-weight:600;}
[class*="st-key-card-"], [data-testid="stMetric"] {background:#fff; border-radius:16px;
  box-shadow:0 6px 24px rgba(16,24,64,.07);}
.stButton button {border-radius:10px; font-weight:600;}
.stButton button[kind="primary"] {background:linear-gradient(135deg,#6655f2,#5544d6); border:0;}
.chip {display:inline-block; border-radius:999px; padding:4px 12px; margin:0 6px 6px 0;
  font-size:12px; font-weight:600; background:#f1f2f8; color:#565d7a;}
.high {background:#fdecec; color:#a32626;}
.medium {background:#fff5dc; color:#7a5200;}
.low {background:#e8f8ef; color:#17663c;}
</style>"""


def header() -> None:
    st.html(CSS)
    st.html('<div class="hero"><div class="eyebrow">✨ AI ORGANISER</div>'
            '<h1>Paste. Organise.<br><span>Get it done.</span></h1>'
            'Turn messy meeting notes and voice notes into a clear list of what to do.</div>')


def next_card(task: str) -> None:
    st.html(f'<div class="next"><div class="eyebrow">DO THIS NEXT</div>{escape(task)}</div>')


def chips(priority: str, owner: str, due: str) -> None:
    st.html(f'<span class="chip {priority}">{priority.title()} priority</span>'
            f'<span class="chip">👤 {escape(owner)}</span>'
            f'<span class="chip">📅 {escape(due)}</span>')
