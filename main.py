"""Cat's Out-of-Office entry.

Writes the cat's one-line auto-reply to /output/entry.txt.
The joke escalates like a support desk: a closed door is an
emergency from either side, and the final escalation is the
one every cat owner dreads, saved for the good rug.
"""

from pathlib import Path

# The staff is the human. The cat, naturally, is management
# and now also the entire support department.
OPENING = "Out of office: my staff is on vacation, so support is me now."

LEVELS = [
    "Level 1: meow at the door.",
    "Level 2: meow from the other side.",
    "Level 3: throw up on the good rug.",
]


def build_reply() -> str:
    """Assemble the single-line auto-reply."""
    return " ".join([OPENING, *LEVELS])


def main() -> None:
    reply = build_reply()
    assert 1 <= len(reply) <= 200
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(reply, encoding="utf-8")


if __name__ == "__main__":
    main()
