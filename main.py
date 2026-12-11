"""Write the one-line honest restart popup to /output/entry.txt."""
import os

LINE = "Restart required: we waited until your unsaved doc, 40 tabs, and 9-minute deadline aligned to install an AI button you'll never press. [Restart now] [Pretend 4 minutes is a choice]"


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
