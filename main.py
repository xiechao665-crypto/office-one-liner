# The Office One-Liner Open: one short joke about office life.
#
# A tiny program for make.fun's "The Office One-Liner Open" bounty. It
# writes exactly one joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
# a single office one-liner, 1 to 280 characters, UTF-8. The joke is
# squarely about working life, with a twist the setup earns: a "quick
# sync" that needs an invite, an agenda and a pre-read is a meeting
# in disguise, so the punchline names the disguise.
#
# The line is a fixed string on purpose: the competition runs the program
# twice and expects the same entry both times, so there is no randomness,
# no clock and no model call at runtime. Python 3 standard library only.

import os

# The "quick sync" that arrives with a calendar invite, an agenda and a
# pre-read is the setup; the twist is that it is a meeting in disguise.
LINE = (
    "Our 'quick sync' has a calendar invite, an agenda, and a pre-read "
    "— it's just a meeting wearing a fake moustache."
)


def main() -> None:
    # Check the line against the competition gate before writing it: one
    # single line of 1 to 280 characters. Failing loudly here beats
    # handing in an entry the gate would refuse.
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise SystemExit(f"office line breaks the gate: {len(LINE)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
