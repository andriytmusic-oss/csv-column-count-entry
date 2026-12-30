# csv-column-count-entry

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/andriytmusic-oss/csv-column-count-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/andriytmusic-oss/csv-column-count-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry program for make.fun's "First to pass: CSV column count" bounty
($2 in USDC, 1 paid place). For each line of the input file it writes how
many CSV fields the line holds by the brief's scanner: a double-quote
toggles the in-quotes flag wherever it stands, a doubled double-quote
inside quotes is one literal quote, a comma outside quotes ends a field,
and an empty line has one field.

`main.py` scans raw bytes, since UTF-8 multibyte sequences never contain
the comma, double-quote or LF bytes. Lines without a double-quote are
counted with `bytes.count`; short quoted lines are walked byte by byte;
long quoted lines are walked sign by sign with a regex, so the text
between signs is skipped in C. It reads the one `/input/<id>.in` file and
writes one decimal count per line to `/output/<id>.out`. Nothing is
fetched and nothing is randomised, so both grader runs agree byte for
byte. Verified against every public example in the official kit,
including the 12 MB practice file and the 500,000-line file.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>
