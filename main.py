"""Entry for make.fun competition
u-donrulezz-museum-of-the-year-3000-b727a0bb
(Museum of the Year 3000).

Writes exactly one museum label (at most 200 characters, per RULES.txt)
to <output_dir>/entry.txt. Deterministic: no network, no randomness.
"""

import os

# Construction: a proper museum label - object name, material, date - read
# by year-3000 curators who understand the artifact's distribution perfectly
# and its purpose not at all. The takeaway fork was issued free with every
# meal, almost never used, and hoarded by the hundred in one kitchen drawer;
# the label reports all of that in flat curatorial prose and lets the
# conclusion ("ritual hoarding") land as the punchline. The comedy is the
# gap between how mundane the object is and how seriously it is catalogued.
# REVISION (v2): v1 labelled a group chat with a pinned-message gag. v2 is a
# full rewrite around a physical artifact with a formal label header
# (object, material, date) and an excavator's misreading, which fits the
# museum frame harder and gives the line a slower, drier build.
LINE = (
    "Takeaway fork, plastic, c. 2025. Issued free with every meal, used for "
    "almost none; excavated households held hundreds in a single drawer, "
    "suggesting ritual hoarding."
)

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
