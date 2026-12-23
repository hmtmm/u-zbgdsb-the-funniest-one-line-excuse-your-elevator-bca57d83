"""An elevator explains itself, and it is holding a grudge.

The joke needs a machine voice, not a tired-worker voice, so the excuse
is petty and specific: named floors, a named passenger, one particular
button, and an exact count — third time this week — because a machine
would keep count. The elevator is not broken and not resting; it is
settling a score, and the punchline lands in the back half, when the
prankster is left sitting with his own joke in the dark.
"""

import os

MAX_CHARS = 160

LINE = (
    "I stopped between 7 and 8 because the man from 9 pressed my alarm "
    "button for the third time this week, so now he can sit with his "
    "joke in the dark."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, max {MAX_CHARS}"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "round-trip mismatch"
    assert written.strip() == LINE and written.count("\n") == 1

    print(LINE)
    print(f"{len(LINE)} characters, {len(LINE.split())} words -> {out_path}")


if __name__ == "__main__":
    main()
