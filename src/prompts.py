"""System prompt sent to the model."""

# TODO: write and refine this. It should require:
#  - JSON only: {"summary": str, "action_items": [{"task", "owner", "due_date"}]}
#  - "TBD" for owner / due_date unless the notes state them
#  - an empty action_items list when there are no tasks
SYSTEM_PROMPT = ""
