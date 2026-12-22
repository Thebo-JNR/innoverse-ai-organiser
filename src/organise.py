"""Sort tasks into the groups shown on the dashboard."""
from datetime import date, timedelta

GROUPS = ["Overdue", "Today", "Next 7 days", "Later", "Needs a date", "Done"]
RANK = {"high": 0, "medium": 1, "low": 2}


def group_for(task: dict, today: date) -> str:
    if task["done"]:
        return "Done"
    if task["due_date"] == "TBD":
        return "Needs a date"
    due = date.fromisoformat(task["due_date"])
    if due < today:
        return "Overdue"
    if due == today:
        return "Today"
    return "Next 7 days" if due <= today + timedelta(days=7) else "Later"


def next_up(tasks: list[dict], today: date) -> dict | None:
    """The one task to do now: overdue/today first, then priority, then date."""
    open_tasks = [t for t in tasks if not t["done"]]
    return min(open_tasks, default=None, key=lambda t: (
        group_for(t, today) not in ("Overdue", "Today"),
        RANK[t["priority"]],
        "9999" if t["due_date"] == "TBD" else t["due_date"],
    ))
