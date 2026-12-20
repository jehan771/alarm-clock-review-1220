"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes a single one-line review of my alarm clock to entry.txt in the
output directory. The line is 120 characters, inside the 1-140 gate,
and is written with no trailing newline so the character count the
gate sees is exactly the line itself.
"""

# The review. One star, because the snooze button runs waking up like a
# subscription I never agreed to: nine minutes at a time, it auto-renews
# with a shriek, and the only way to cancel is to actually get up.
REVIEW = (
    "One star: its snooze button is a subscription — nine minutes "
    "at a time, auto-renews with a shriek, cancel by getting up."
)


def main() -> None:
    import os
    from pathlib import Path

    # The harness points MAKEFUN_OUTPUT_DIR at the graded output folder;
    # fall back to /output, where the gate looks for entry.txt.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
