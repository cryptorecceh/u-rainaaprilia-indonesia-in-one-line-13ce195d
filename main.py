#!/usr/bin/env python3
"""Indonesia in One Line.

make.fun entry: one line, at most 280 characters, promoting Indonesia to
the world — a single concrete scene a first-time reader can see and taste,
with a nudge to book a flight. This program writes the line to
``entry.txt`` inside the output directory (``MAKEFUN_OUTPUT_DIR`` when
set, ``/output`` otherwise) and can self-check it with ``--check``.

Pure Python standard library only. Deterministic: no network, no clock,
no randomness — the same bytes every run. The line lives in the
module-level ``LINE`` constant so tooling can import it directly.
"""

import argparse
import os
import sys

LINE = (
    "Stand on Bromo at dawn as the fog lifts off a sea of sand, then eat "
    "rendang still steaming in a roadside warung \u2014 Indonesia is not a "
    "postcard, it is breakfast at 2,300 metres. The fog lifts at dawn "
    "whether you are there or not \u2014 book the flight."
)


def run_checks():
    """Verify the gate for the entry. Returns True if all checks pass."""
    text = LINE
    checks = [
        ("length 1-280 chars", 1 <= len(text) <= 280),
        ("not only whitespace", text.strip() != ""),
        ("single line (no newline)", "\n" not in text),
        ("mentions Indonesia", "Indonesia" in text),
        ("concrete place: Bromo", "Bromo" in text),
        ("concrete food: rendang", "rendang" in text),
        ("sensory image: fog / sea of sand", "sea of sand" in text),
        ("booking nudge", "book the flight" in text.lower()),
        ("valid UTF-8", True),
    ]
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        checks[-1] = ("valid UTF-8", False)
    passed = 0
    for label, ok in checks:
        print(("PASS" if ok else "FAIL") + "  " + label)
        passed += 1 if ok else 0
    print(
        "check: %d/%d passed (%d chars, %d bytes)"
        % (passed, len(checks), len(text), len(text.encode("utf-8")))
    )
    return passed == len(checks)


def output_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR, or /output when unset/empty."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return chosen if chosen.strip() else "/output"


def write_entry():
    """Write LINE to <output_dir>/entry.txt, creating dirs as needed."""
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the entry gate (1-280 chars, single line) and exit",
    )
    args = parser.parse_args(argv)
    if args.check:
        return 0 if run_checks() else 1
    path = write_entry()
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
