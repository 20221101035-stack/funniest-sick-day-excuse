#!/usr/bin/env python3
"""Write one original sick-day excuse to /output/entry.txt.

Competition: The Funniest Sick-Day Excuse (make.fun, program/v1).
Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only whitespace.
Only the Python standard library is used.
"""

import os

# The excuse: a half-believable health scare (the watch flatlining) with the
# punchline landing on the last clause — the narrator takes the day off
# either way. Fresh angle, no fever / dog / dead-grandmother cliche.
EXCUSE = (
    "My smartwatch says my heart rate hasn't moved since 3am, so either "
    "I'm dying or it's learned to lie, and either way I'm staying in bed."
)

# Gate limits: 1-200 characters, UTF-8, not only whitespace.
MAX_CHARS = 200


def main() -> None:
    text = EXCUSE.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(f"entry length {len(text)} out of range")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
