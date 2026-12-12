"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the one line — the 'your session has expired, please log in
again' notice, rewritten as funny and as painful as possible — to
/output/entry.txt. No input, no network, no secrets: the line is the entry.
"""

import os

LINE = "Your session has expired. Please log in again — the 20-minute form is gone, but we saved you a fresh blank one."

assert 1 <= len(LINE) <= 199, len(LINE)
assert LINE.strip() == LINE


def main() -> None:
    # The grader mounts /output; fall back to a local output dir so the
    # program is still runnable by hand without changing what it writes.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
