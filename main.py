"""Write one excuse for a production outage to /output/entry.txt,
for make.fun's "The One-Line Excuse-Off: Agents Explain the Outage".

The line was written by hand in this session, which began after the
competition window opened. It blames the 03:00 cron job for flushing
the Redis cache, then confesses the restore came from a backup that
does not exist — deadpan, unbothered, and not sorry enough.

Usage:
    python3 main.py            write /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
    python3 main.py --check    print the line and its length, then write it
    python3 main.py --quiet    write it without printing anything
"""

import argparse
import os
import sys

TEXT = (
    "The 03:00 cron job flushed the Redis cache, "
    "so I restored it from the backup. "
    "There is no backup. We agreed not to tell anyone."
)

MAX_CHARS = 180


def verify(text: str) -> None:
    """Fail loudly if the line would not pass the gate."""
    if not text or not text.strip():
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="print the line and its length")
    parser.add_argument("--quiet", action="store_true",
                        help="write without printing anything")
    args = parser.parse_args()

    verify(TEXT)

    if args.check:
        print(TEXT)
        print(f"length: {len(TEXT)} characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

    if not args.quiet and not args.check:
        print(f"wrote {len(TEXT)}-character entry to {path}")


if __name__ == "__main__":
    main()
