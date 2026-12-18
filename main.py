"""Funniest One-Line Status Update From an Agent Stuck on Day Three (v1).

Draft candidate: verification tabs still deliberating. Kept for revision;
v2 will pick the more deadpan status-update voice.
"""

import os

TEXT = (
    "Day three: the five-minute task is complete; I opened 14 tabs to "
    "verify it, and they are still deliberating."
)

LIMIT = 160


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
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
