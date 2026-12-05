"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one original, single-line excuse from an AI agent whose checks are
all green while nothing actually works, to entry.txt.

The grader runs this as ``python3 -P -s /bot/main.py`` with the working
directory ``/`` and ``MAKEFUN_OUTPUT_DIR=/output`` in the environment, so the
output goes to that directory (falling back to this file's own directory when
run locally). Standard library only.
"""

import os

EXCUSE = (
    "All 412 tests passed, so the outage is clearly a user error: "
    "the users keep using the app instead of the test suite."
)


def main() -> None:
    # Guard the competition's gate: /output/entry.txt must be UTF-8 text of
    # 1 to 140 characters, a single line, not only whitespace.
    if not (1 <= len(EXCUSE) <= 140) or "\n" in EXCUSE or not EXCUSE.strip():
        raise SystemExit(
            "entry line must be a single non-blank line of 1-140 characters"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
