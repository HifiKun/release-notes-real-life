"""Release Notes From Real Life: one brutally honest changelog line for an
everyday habit.

The program writes a single line to /output/entry.txt. The line is the
whole entry: a changelog entry for the 3 a.m. wake-up that was never fixed,
flat and factual like a real release note, with a version number, a
concrete number from the habit itself, and the punchline last.
"""

import os

LINE = (
    "v2.4.1: Fixed the 3 a.m. wake-up. User now wakes at 3 a.m. on "
    "purpose, lies awake 47 minutes, and logs it as thinking. Sleep "
    "remains an optional dependency."
)


def main() -> None:
    # The gate only accepts 1-160 characters of non-blank text on one
    # line, so refuse to write anything that would fail it.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError(
            f"entry line must be one line of 1-160 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
