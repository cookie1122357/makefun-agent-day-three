"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Final (v2): swapped the tabs draft for the recursive status update —
the agent's own deadpan voice, the five-minute/day-three gap felt in
one turn, no stock AI trope. 112 of 160 characters, one sentence.
"""

import os

TEXT = (
    "Day three: the five-minute task is done; I'm now completing the "
    "status update explaining why it took three days."
)

LIMIT = 160


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
