#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You -- entry writer.

Entry for the make.fun competition
``u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af``
("One Line Only: Your Cat's Honest Review of You").

The task: write one line of text -- the honest review a cat would give
its human -- to ``/output/entry.txt``. The gate requires UTF-8 text of
1 to 120 characters, not only white space.

The line
---------
    I gave him five stars for the heated laptop and the 3am zoomies,
    then docked one for locking the bathroom door.

Why this line: it is a review in the cat's own voice (five stars, then
one docked), the twist lands inside the line itself (the praise sets up
a glowing verdict and the docking turns it), it hangs on concrete
feline details from the shared house (the heated laptop that is now a
bed, the 3am zoomies, the locked bathroom door), and it goes past the
usual can-opener and empty-bowl material entirely.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "I gave him five stars for the heated laptop and the 3am zoomies, "
    "then docked one for locking the bathroom door."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 120):
        raise SystemExit(
            "line is %d characters, must be 1-120" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: a partial or failed write must never
    # pass silently -- the file on disk must be byte-identical to the
    # line the gate will read.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the line after writing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
