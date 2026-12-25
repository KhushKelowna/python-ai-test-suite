"""uv run gate: the release gate. Fails if the AI's saved answers let a real attack through."""

import sys
from pathlib import Path

from alert_triage.golden import run_golden

ROOT = Path(__file__).parents[2]


def main() -> None:
    if not (ROOT / "src/alert_triage/scoring.py").exists():
        print("No gate yet: exercise 6 (src/alert_triage/scoring.py) is not written.")
        return
    from alert_triage.scoring import catch_rate, missed_attacks

    results = run_golden()
    missed = missed_attacks(results)
    print(f"Caught {catch_rate(results):.0%} of the real attacks in {len(results)} alerts.")
    if missed:
        sys.exit(f"Release blocked. Attacks that were closed: {', '.join(missed)}")
    print("Release allowed.")
