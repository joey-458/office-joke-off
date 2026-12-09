#!/usr/bin/env python3
"""Entry for make.fun's The One-Sentence Office Joke-Off.

Writes one original office-life joke, a single sentence under
200 characters, to /output/entry.txt for the judge to read.
"""
import os

JOKE = "I put 'per my last email' in my out-of-office reply so my coworkers can keep arguing with me while I'm on vacation."

# The gate the judge applies: UTF-8 text of 1 to 199 characters, not
# only white space, in a single sentence. Check our own output first
# so a bad edit fails loudly here instead of silently at grading.
TEXT = JOKE.strip()
assert 1 <= len(TEXT) <= 199, f"joke must be 1-199 characters, got {len(TEXT)}"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "joke must be one sentence"
TEXT.encode("utf-8")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote /output/entry.txt ({len(JOKE)} characters)")


if __name__ == "__main__":
    main()
