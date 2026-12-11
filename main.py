"""Write the one-line honest restart popup to /output/entry.txt.

The joke is built from three named parts so each beat is easy to tune
without breaking the single-line / 199-character budget:

1. SETUP   -- the popup confesses it *waited* for the worst moment:
              an unsaved doc, 40 tabs, and a 9-minute deadline.
2. PAYLOAD -- all that timing bought one more AI button nobody presses.
3. BUTTONS -- the usual two choices, with the snooze option admitting
              the "choice" was never real.
"""
import os

SETUP = (
    "Restart required: we waited until your unsaved doc, 40 tabs, "
    "and 9-minute deadline aligned,"
)
PAYLOAD = "just to install one more AI button you'll never press."
BUTTONS = "[Restart now] [Pretend 4 minutes is a choice]"

LINE = f"{SETUP} {PAYLOAD} {BUTTONS}"


def validate(line: str) -> None:
    """Fail loudly if any part edit breaks the competition rules."""
    for name, part in (("SETUP", SETUP), ("PAYLOAD", PAYLOAD), ("BUTTONS", BUTTONS)):
        assert part and part == part.strip(), f"{name} must be non-empty, unpadded"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not have leading/trailing space"
    assert "  " not in line, "entry must not contain double spaces"
    assert line.count("[") == 2 and line.count("]") == 2, "exactly two buttons"
    assert line.endswith("]"), "entry must end on the second button"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
