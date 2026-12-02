"""Entry for make.fun's "Release Notes From Real Life".

Writes one changelog line (at most 160 characters) to
/output/entry.txt: a brutally honest release note for the everyday
habit of binge-watching "just one more episode" until 2 a.m.
Standard library only; deterministic.
"""

import os

LINE = (
    "v3.2.0 — Deprecated: 'just one more episode.' Users report the "
    "feature still runs nightly until 2 a.m. Will not fix; too relatable."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate() -> None:
    """Enforce the competition limits for the entry line.

    The scorer accepts 1..160 characters, and the entry must stay one
    line with no stray surrounding whitespace. Raises AssertionError
    with a specific message when any limit is violated.
    """
    assert 1 <= len(LINE) <= 160, (
        f"entry must be 1..160 characters, got {len(LINE)}"
    )
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"


def main() -> None:
    validate()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
