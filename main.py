"""Cat Hotel Review: One Line, No Mercy.

Writes one funny one-line hotel review a cat would leave for its
human to /output/entry.txt. Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "Room service serves dinner on the floor, housekeeping vacuums my chair, the concierge opens doors on his own schedule \u2014 one star, and I have already rebooked."
# The joke is the reviewer's contradiction: every complaint is framed
# in hotel language (room service, housekeeping, concierge) and each
# one is a perfectly normal cat life — dinner on the floor, a vacuumed
# napping chair, a door opened on the human's schedule — then the
# punchline flips the one-star rating on its head: the cat has already
# rebooked. No knocked glass, no 3am feeding, no cardboard box: the
# freshness is the hotel-staff vocabulary carrying ordinary cat
# grievances, and the last four words are the laugh.

MAX_CHARS = 159


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-159 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
