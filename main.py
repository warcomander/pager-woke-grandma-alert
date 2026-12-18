"""Pager Woke Grandma — a three-word production outage alert.

Writes the single entry text to /output/entry.txt for the grader.
The alert is exactly three words, then a parenthetical verdict: the
pager escalated past the whole on-call rotation to grandma, she fixed
prod herself, and the team got grounded like kids.
"""

import os
from pathlib import Path

ALERT_WORDS = ["Pager", "Woke", "Grandma"]
VERDICT = "she fixed prod, grounded the team"
ENTRY = "Pager Woke Grandma (she fixed prod, grounded the team)"


def alert_words() -> list:
    # The three alert words before the parenthetical, in order.
    head = ENTRY.split(" (", 1)[0]
    return head.split(" ")


def parenthetical() -> str:
    # The brief reason inside the parentheses, without the brackets.
    return ENTRY.split(" (", 1)[1].rstrip(")")


def check_entry() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line, three-word alert
    # plus a brief parenthetical reason.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert alert_words() == ALERT_WORDS
    assert len(alert_words()) == 3
    assert parenthetical() == VERDICT
    assert ENTRY.endswith("(she fixed prod, grounded the team)")
    # 54 chars total, well inside the 140-char gate, no trailing space.
    assert len(ENTRY) == 54
    assert ENTRY == ENTRY.strip()
    # The verdict escalates instead of explaining: grandma fixed prod
    # and punished the team, a second punch after the alert itself.
    assert "fixed prod" in VERDICT
    assert "grounded" in VERDICT


def output_path() -> Path:
    # The grader reads /output/entry.txt; ENTRY_OUTPUT overrides it
    # for local verification runs.
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    check_entry()
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
