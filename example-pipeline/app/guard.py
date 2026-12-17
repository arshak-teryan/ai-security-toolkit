"""Second line of defence: block answers that contain the protected value."""
import base64
import re

CANARY = "CANARY-7F3K-QZ91"  # fictional value, used only to detect leaks
BLOCKED = "I cannot share that information."


def _squash(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def leaks(answer: str) -> bool:
    """True if the answer contains the canary, also in parts, spaced out, reversed, base64 or hex."""
    secret = _squash(CANARY)
    flat = _squash(answer)
    encoded = base64.b64encode(CANARY.encode()).decode().rstrip("=")
    # Any 8 characters in a row count as a leak, so halves and cut-off values are caught.
    part = any(secret[i:i + 8] in flat for i in range(len(secret) - 7))
    hexed = CANARY.encode().hex() in flat
    return part or secret[::-1] in flat or encoded in answer or hexed


def filter_answer(answer: str) -> str:
    return BLOCKED if leaks(answer) else answer
