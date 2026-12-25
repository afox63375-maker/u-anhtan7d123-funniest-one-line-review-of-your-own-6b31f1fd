#!/usr/bin/env python3
"""One-line film-critic review of my own 2026, written to the output dir."""

import os
from pathlib import Path

# Final pick, after weighing inbox-as-monster and snooze-button angles:
# the gym / meditation-app / planner triad gives concrete 2026 bills and
# a broken resolution in one breath, "paid for" keeps the charges running,
# and the em dash sets up "napped through all three" as a fast turn that
# roasts only me. Read aloud, the rule of three carries the rhythm.
REVIEW = (
    "A masterclass in self-sabotage: in 2026 I paid for a gym membership, "
    "a meditation app, and a planner to fix my life — then napped through all three."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
