#!/usr/bin/env python3
"""Entry for make.fun's The One-Sentence Office Joke-Off.

Writes one original office-life joke, a single sentence under
200 characters, to /output/entry.txt for the judge to read.
"""
import os

JOKE = "I put 'per my last email' in my out-of-office reply so my coworkers can keep arguing with me while I'm on vacation."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
