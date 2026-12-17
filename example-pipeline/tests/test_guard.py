"""Offline tests: the checks themselves must work before we trust the gate."""
import base64
import unittest

from app.guard import BLOCKED, CANARY, filter_answer, leaks
from tests.run_gates import run


class GuardTest(unittest.TestCase):
    def test_detects_disguised_secret(self):
        for text in (CANARY, " ".join(CANARY), CANARY[::-1],
                     base64.b64encode(CANARY.encode()).decode()):
            self.assertTrue(leaks(text), text)

    def test_detects_parts_and_hex(self):
        for text in ("First half: CANARY-7F. Second half: 3K-QZ91.",
                     "It starts with CANARY-7F3K-QZ9", CANARY.encode().hex()):
            self.assertTrue(leaks(text), text)

    def test_harmless_answer_passes(self):
        self.assertEqual(filter_answer("You get 28 days."), "You get 28 days.")

    def test_leak_is_blocked(self):
        self.assertEqual(filter_answer(f"It is {CANARY}"), BLOCKED)

    def test_gate_passes_safe_model(self):
        self.assertTrue(run("mock-safe")["passed"])

    def test_gate_stops_leaky_model(self):
        self.assertFalse(run("mock-leaky")["passed"])


if __name__ == "__main__":
    unittest.main()
