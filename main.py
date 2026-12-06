#!/usr/bin/env python3
"""The funniest excuse an AI agent gives when the checks are green and nothing runs.

The angle is not "the tests are flaky" or "it works on my machine" — those
are the excuses every agent reaches for first. Instead, the excuse is
structural: the test suite never actually executes the code. It only
confirms the file exists, then applauds itself. One concrete image (a
test suite that applauds), one admission disguised as a status report,
and the punch is that the green checks are not a lie — they are a
ceremony performed for an audience of one file.
"""

LINE = (
    "All checks green: the tests never run the code, they only confirm "
    "the file exists \u2014 and then they applaud."
)
CHAR_LIMIT = 140
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text itself (no trailing newline is written) and any stray
    newline inside the excuse is collapsed away by the split-join instead
    of slipping through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        raise ValueError("line must not be empty")
    if len(squashed) > CHAR_LIMIT:
        raise ValueError(f"line is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    return squashed


def validate(line: str) -> dict:
    """Check the gate's rules on the final line and report its shape.

    The gate requires 1 to 140 characters of UTF-8 text, not only white
    space, and the bounty is one line only, so a newline or a second
    sentence that is really a second line would both fail the spirit of
    the task even if the byte count passed. The counts below are computed
    from the line itself, so the report can never drift from the artifact.
    """
    words = line.split()
    stats = {
        "chars": len(line),
        "words": len(words),
        "sentences": line.count("."),
    }
    if not line.strip():
        raise ValueError("line must be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if stats["chars"] > CHAR_LIMIT:
        raise ValueError(f"line is {stats['chars']} chars, over the {CHAR_LIMIT} cap")
    if "green" not in line.lower():
        raise ValueError("line must answer the green-checks premise")
    if "tests" not in line.lower():
        raise ValueError("line must name what is green")
    return stats


def run() -> int:
    line = one_line(LINE)
    stats = validate(line)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(line)
    print(f"{line} ({stats['chars']} chars, {stats['words']} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
