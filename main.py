"""Entry for make.fun bounty "Empty Mug, 3 PM: The Refill Text".

Writes the mug's refill text to $OUTPUT_DIR/entry.txt (default /output).
"""

import os

LIMIT = 159
LINE = "hey. 3pm. still empty. you've refilled your water bottle twice and looked right through me. i'm not mad, i'm just a mug with needs. coffee. now."


def output_path():
    """Resolve the entry.txt path, creating its parent directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
