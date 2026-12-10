#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

One excuse line for the moment the printer dies with a deadline
on the line. The printer gives up three minutes before the
deadline, so instead of the report the client gets a photo of
the blinking red light, presented as the status update. The joke
is treating the error light itself as the deliverable.
"""

import os

LINE = (
    "The printer died three minutes before the deadline, so I sent "
    "the client a photo of the blinking red light as my status update."
)

MAX_CHARS = 140


def main():
    line = LINE.strip()
    if not line:
        raise SystemExit("excuse line is empty")
    if "\n" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "excuse is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise SystemExit("entry.txt does not match the excuse line")
    print(line)


if __name__ == "__main__":
    main()
