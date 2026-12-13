#!/usr/bin/env python3
"""Wallet Yelp entry: the wallet reviews its owner's spending."""

import os

REVIEW = {
    "stars": "One star",
    "complaint": (
        "he treats me like an emergency fund for snacks, subscriptions, "
        "and 'limited-time' deals, then acts shocked that I am empty "
        "and emotionally unavailable."
    ),
}


def render() -> str:
    return f"{REVIEW['stars']}: {REVIEW['complaint']}"


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")


if __name__ == "__main__":
    main()
