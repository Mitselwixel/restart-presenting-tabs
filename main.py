"""Restart required: the honest one-line popup.

Real update popups are polite about the countdown and silent about
the timing. This one says the quiet part: the restart is scheduled
for the worst possible moment, in front of an audience, and the
40 tabs are the casualty everyone gets to watch. The tabs closing
is the last image, because that is the part that actually hurts.
"""

import os

# Bounty gate: the judged text is read from entry.txt inside
# MAKEFUN_OUTPUT_DIR (default /output), not from stdout. Writing the
# file explicitly is what makes the entry score instead of coming
# back null, so main() must always create that directory and file.
ENTRY = (
    "Restart required in 10 minutes \u2014 ideally while you're presenting, "
    "so everyone can watch your 40 tabs close."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
