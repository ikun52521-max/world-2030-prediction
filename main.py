#!/usr/bin/env python3
"""Write one funny, eerily plausible prediction for daily life in 2030.

The gate wants 1 to 180 characters of UTF-8 on a single line in
/output/entry.txt. The prediction below was written from scratch for
this bounty: smart appliances with opinions, and one human habit no
amount of technology will ever fix.
"""

import os

LINE = (
    "In 2030 my fridge will judge my 2 a.m. cheese, my doorbell will "
    "gossip with the neighbors', and I will still say 'you too' when "
    "the waiter tells me to enjoy my meal."
)


def entry_text() -> str:
    """Return the prediction, checked against the 180-char cap."""
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must stay on one line"
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.startswith("In 2030"), "prediction names the year"
    return LINE + "\n"


def main() -> None:
    """Write the prediction to /output/entry.txt (or ./entry.txt)."""
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
