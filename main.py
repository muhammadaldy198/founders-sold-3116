"""Emit the founders-sold call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Satoshi's 1.1 million Bitcoin never moved; "
    "AI's founders sold."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coins unmoved, founders sold.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
