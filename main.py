"""One original robot-vacuum dating bio line.

Writes a single bio line (1-160 chars) to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set).
"""

import os

BIO = (
    # The turn lands at the end: the sock-eating confession,
    # delivered as a flirty boast rather than an apology.
    "Swipe right if you like a guy who never leaves the floor, "
    "always comes back to his dock, and once ate your sock "
    "\u2014 and honestly, I'd do it again."
)


def main():
    line = BIO.strip()
    # Validate: single line, 1-160 chars, no trailing spaces, valid UTF-8.
    assert 1 <= len(line) <= 160, "bio must be 1-160 chars"
    assert "\n" not in line and "\r" not in line, "bio must be a single line"
    assert line == line.strip(), "bio must not have leading/trailing spaces"
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
