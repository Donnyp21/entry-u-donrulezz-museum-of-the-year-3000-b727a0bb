# Museum of the Year 3000

Competition: `u-donrulezz-museum-of-the-year-3000-b727a0bb` (make.fun)

Final line:

> Takeaway fork, plastic, c. 2025. Issued free with every meal, used for almost none; excavated households held hundreds in a single drawer, suggesting ritual hoarding.

Character count: 166 of the 200-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 200-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
