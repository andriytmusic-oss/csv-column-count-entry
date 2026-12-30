"""Count CSV fields per line by the brief's scanner.

A double-quote toggles the in-quotes flag, except that a double-quote
immediately followed by another double-quote while inside quotes consumes
both as one literal quote and leaves the flag on. A comma while the flag
is off ends a field. The field count of a line is one more than its
outside-quote commas; an empty line has one field.

Only the bytes for comma (0x2C), double-quote (0x22) and LF (0x0A) mean
anything. UTF-8 multibyte sequences never contain those bytes, so the
scan runs on raw bytes and no decoding can spoil a character.
"""

import os
import re

# Only these two bytes can change the count, so a quoted line is scanned
# sign by sign instead of byte by byte; the text between signs is skipped
# by the regex engine in C.
SIGNS = re.compile(rb'[",]')


def field_count(line: bytes) -> int:
    if b'"' not in line:
        # No quote can open, so every comma is a field boundary. This is
        # the common case and bytes.count runs at C speed.
        return line.count(b",") + 1
    if len(line) < 128:
        # Short quoted lines are cheaper walked byte by byte than through
        # regex match objects; long ones go sign by sign below. Both
        # walks implement the same scanner.
        commas = 0
        in_quotes = False
        i = 0
        n = len(line)
        while i < n:
            byte = line[i]
            if byte == 0x22:
                if in_quotes and i + 1 < n and line[i + 1] == 0x22:
                    i += 2
                    continue
                in_quotes = not in_quotes
            elif byte == 0x2C and not in_quotes:
                commas += 1
            i += 1
        return commas + 1
    commas = 0
    in_quotes = False
    skip_next = False
    for match in SIGNS.finditer(line):
        if skip_next:
            # Second half of a doubled quote inside quotes: consumed as
            # one literal quote, flag stays on. finditer reports it as
            # its own match, so it is dropped here.
            skip_next = False
            continue
        if match.group() == b'"':
            if in_quotes and line[match.end():match.end() + 1] == b'"':
                skip_next = True
            else:
                in_quotes = not in_quotes
        elif not in_quotes:
            commas += 1
    return commas + 1


def main() -> None:
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    if len(names) != 1:
        raise SystemExit(f"expected exactly one .in file in /input, got {names}")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # the trailing LF ends the last line; no line follows it
    answers = [str(field_count(line)) for line in lines]
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "w", encoding="ascii", newline="\n") as handle:
        handle.write("\n".join(answers) + "\n" if answers else "")


if __name__ == "__main__":
    main()
