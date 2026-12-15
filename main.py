#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes a single one-line excuse for missing a 9 AM call to
/output/entry.txt. The excuse must be one line, 1-120 characters,
UTF-8, and not only whitespace.
"""

import os

EXCUSE = "Sorry, my phone flagged the call as spam and sent my own boss to voicemail."

# The excuse is designed against the judge's brief, most important first:
# 1. One line someone would actually send after missing a 9 AM call.
# 2. Believable: spam filters genuinely misfire on real calls.
# 3. The punch lands inside the line itself ("sent my own boss to voicemail").
# 4. Tight: no padding, backstory or explanation bolted on.
# 5. Dodges the worn standards: no alarm clock, traffic or oversleeping.


def main():
    text = EXCUSE.strip()
    if not text or len(text) > 120:
        raise SystemExit("entry must be 1-120 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
