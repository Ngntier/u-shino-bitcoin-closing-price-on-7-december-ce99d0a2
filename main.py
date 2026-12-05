"""Emit the Bitcoin 7 December closing-price call for make.fun.

The call itself lives in CALL_TEXT below. The program validates the text
against the competition gate (UTF-8, 1-240 chars, exactly one USD price,
exactly one sentence) and writes it, with no trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import re
import sys

CALL_TEXT = (
    "Bitcoin closes 7 December at $42,418, holding just above the "
    "flash-crash low as hourly liquidations collapse and the forced-selling "
    "cascade runs dry."
)

PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+(?:\.\d+)?")


def check_call(text):
    """Return a list of gate failures; empty means the text is valid."""
    problems = []
    if not text or not text.strip():
        problems.append("empty")
    if not 1 <= len(text) <= 240:
        problems.append("length %d outside 1-240" % len(text))
    if len(PRICE_RE.findall(text)) != 1:
        problems.append("must contain exactly one USD price")
    bare = re.sub(r"\d+\.\d+", "", text)
    if bare.count(".") != 1:
        problems.append("must be exactly one sentence")
    return problems


def main():
    failures = check_call(CALL_TEXT)
    if failures:
        for failure in failures:
            print("gate failure: %s" % failure, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(CALL_TEXT.encode("utf-8"))
    print("wrote %d chars to %s" % (len(CALL_TEXT), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
