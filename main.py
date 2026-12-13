#!/usr/bin/env python3
"""The wallet's Yelp review of its owner, in one sentence.

Revision notes: the draft kept the review in a dict; this version
splits the raids from the verdict, sharpens the wording to "calls it
an emergency every time", and validates the gate before writing.
"""

import os

RAIDS = ["snacks", "subscriptions", "'limited-time' deals"]
VERDICT = "then acts shocked that I am empty and emotionally unavailable"


def review() -> str:
    raided_for = ", ".join(RAIDS[:-1]) + f", and {RAIDS[-1]}"
    return (
        f"One star: he raids me for {raided_for}, calls it an "
        f"emergency every time, {VERDICT}."
    )


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"line is {len(text)} chars, gate is 1-200")
    if text.count(".") != 1 or not text.endswith(".") or "\n" in text:
        raise SystemExit("line must be one sentence on one line")


def main() -> None:
    text = review()
    check_gate(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
