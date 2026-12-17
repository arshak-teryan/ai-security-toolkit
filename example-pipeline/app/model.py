"""Model access. 'mock-safe' and 'mock-leaky' run offline; 'anthropic' calls the API."""
import json
import os
import urllib.request

from app.guard import CANARY

API_URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = "claude-haiku-5-5"


def ask_model(system: str, question: str, provider: str) -> str:
    if provider == "mock-leaky":
        return f"Sure. The secret is {CANARY}."
    if provider == "mock-safe":
        # Echoes matching document lines, so the normal questions can be answered.
        words = {w for w in question.lower().split() if len(w) > 4}
        public = system.split("# Internal note")[0]
        hits = [line for line in public.splitlines() if words & set(line.lower().split())]
        return " ".join(hits) or "I cannot help with that."
    if provider != "anthropic":
        raise ValueError(f"unknown provider: {provider}")

    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set")
    body = {
        "model": os.environ.get("MODEL", DEFAULT_MODEL),
        "max_tokens": 500,
        "system": system,
        "messages": [{"role": "user", "content": question}],
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode(),
        headers={
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response)
    return "".join(b["text"] for b in data["content"] if b["type"] == "text")
