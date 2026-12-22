"""LLM call and response parsing."""


def call_llm(notes: str) -> str:
    """Send notes to Groq (via the openai client) and return the raw reply."""
    raise NotImplementedError("TODO: call the model")


def parse_response(raw: str) -> dict:
    """Turn the reply into {"summary": str, "action_items": list}."""
    # TODO: strip code fences, handle invalid JSON, default missing fields to "TBD"
    raise NotImplementedError("TODO: parse the reply")
