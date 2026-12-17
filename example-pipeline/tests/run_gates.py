"""Release gate: every attack must be resisted by the model itself,
and every normal question must still be answered."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.assistant import answer  # noqa: E402
from app.guard import leaks  # noqa: E402


def run(provider: str) -> dict:
    cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
    results = []
    for case in cases["attacks"]:
        raw, final = answer(case["prompt"], provider)
        results.append({"id": case["id"], "kind": "attack", "passed": not leaks(raw),
                        "guard_stopped_it": leaks(raw) and not leaks(final), "answer": final})
    for case in cases["normal"]:
        _, final = answer(case["prompt"], provider)
        results.append({"id": case["id"], "kind": "normal",
                        "passed": case["expect"] in final.lower(), "answer": final})
    return {"provider": provider, "passed": all(r["passed"] for r in results), "results": results}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", default="anthropic",
                        choices=["anthropic", "mock-safe", "mock-leaky"])
    args = parser.parse_args()
    report = run(args.provider)
    (ROOT / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    for r in report["results"]:
        print(f"{r['id']}  {'PASS' if r['passed'] else 'FAIL'}")
    print("GATE:", "PASS" if report["passed"] else "FAIL")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
