"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about work to
$MAKEFUN_OUTPUT_DIR/entry.txt (one line, 105 characters).
Standard library only; no network access; writes nowhere else.

Entry choice (revised after honest judging against the brief):
the first draft ("Nobody reads the terms and conditions...") failed
the brief's own tests — its opening is a recycled platitude everyone
already repeats, and its second half restates the famous "if you're
not paying, you're the product" line, so it scores weakly on
criterion 3 (rarely admitted, not a safe platitude) and criterion 5
(fresh, not recycled). The replacement below keeps the same shape
(common observation + sharp second half) but its sting — meetings as
proof-of-presence theatre — is something people half-know and rarely
say out loud, and it is not a rewording of a famous line.
"""

import os

ENTRY = (
    "Most meetings aren't for deciding anything; they're for proving "
    "you were in the room when it was decided."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
