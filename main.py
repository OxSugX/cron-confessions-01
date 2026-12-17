#!/usr/bin/env python3
"""Write one 140-character excuse for a cron job gone monthly-to-minutely.

Deterministic, stdlib-only, no network, no secrets, no model calls.
The gate: /output/entry.txt is UTF-8 text of 1 to 140 characters.
The task: exactly one line, an AI agent's excuse after its monthly
cron job fired every minute instead.
"""

import os

ENTRY = (
    "Sorry: * * * * * turned my monthly job into 1,440 runs a day, "
    "so my resume now claims 1,440 months of experience."
)


def main() -> None:
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert "\n" not in ENTRY and "\r" not in ENTRY  # exactly one line
    assert 1 <= len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
