"""A one-line prediction for 2030, built beat by beat.

The joke is a small escalation. First the robot barista is
impressively competent, then it does the one thing human baristas
famously struggle with, and finally it turns that competence into
gentle concern about the customer's coffee habit.
"""

from pathlib import Path

# Beat one sets the year and the machine in a single breath, so the
# line reads as a prediction rather than a sketch about a cafe.
# "My usual" is the regular's phrase: it quietly says this robot
# has seen the narrator often enough to have opinions by beat three.
OPENING = "In 2030, the robot barista will remember my usual"

# Beat two is the everyday miracle: a correctly spelled name on the
# cup, the tiny victory every coffee drinker recognises at once.
SMALL_MIRACLE = "spell my name right"

# Beat three lets the machine notice what a polite friend might
# notice too. The worry is warm, never scolding, and the number
# three does the comic work without any extra explanation.
GENTLE_WORRY = "politely ask if a third coffee is really the plan"


def prediction_clauses():
    """Return the three clauses in the order the joke needs them."""
    return [OPENING, SMALL_MIRACLE, GENTLE_WORRY]


def assemble_entry():
    """Join the clauses into one sentence with a single full stop."""
    clauses = prediction_clauses()
    # Guard the shape of the joke: if a future edit drops a clause,
    # fail loudly here instead of shipping a flatter line.
    if len(clauses) != 3:
        raise ValueError("the prediction needs exactly three beats")
    for clause in clauses:
        if not clause or clause != clause.strip():
            raise ValueError(f"clause is empty or padded: {clause!r}")
        if clause.endswith("."):
            raise ValueError(f"clause carries its own full stop: {clause!r}")
    return ", and ".join([", ".join(clauses[:2]), clauses[2]]) + "."


def check_entry(text):
    """Refuse anything that is not one clean line inside the limit."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-160")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.startswith("In 2030"):
        raise ValueError("entry must open as a 2030 prediction")
    # One prediction, one sentence: the only full stop is the last
    # character, so the line reads aloud in a single breath.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
