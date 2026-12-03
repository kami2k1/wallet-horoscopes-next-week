#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

One line, 18 words: next week's horoscope for a crypto wallet, written
for make.fun's tired-degen judge. The program writes the line to
/output/entry.txt for the judge to rank.

Candidate lines considered (quality-first: pick the strongest):
  A (chosen): "The stars say next week your wallet buys a coin you can't
     pronounce, panic-sells Tuesday, rebuys higher Friday."
     Horoscope voice + explicit next week; the laugh is the coin you
     can't pronounce; the painful truth is the panic-sell-then-rebuy-
     higher loop, told as a Monday-to-Friday arc in 18 tight words.
  B: "Next week your wallet gains a coin you can't pronounce, loses one
     you loved, still checks the chart at 3am." (20 words)
     Good laugh image, but sits exactly on the 20-word cap and its
     closing beat is weaker than A's "rebuys higher Friday".
  C: "Your wallet's stars say: sell nothing, buy the dip twice, and wake
     at 3am to watch it dip again." (19 words)
     Funny, but leans on stock trading slang ("buy the dip"), which the
     judge's criterion 5 penalises.

Gate: UTF-8 text of 1 to 140 characters, not only whitespace, one line,
at most 20 words.
"""
import os

LINE = "The stars say next week your wallet buys a coin you can't pronounce, panic-sells Tuesday, rebuys higher Friday."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    assert LINE.isascii(), "line must be ASCII-only"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: the file the judge will read must be exactly the
    # line we validated above, not a truncated or re-encoded copy.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, (
        f"entry.txt round-trip mismatch: wrote {len(LINE)} chars, "
        f"read back {len(written)} chars"
    )
    print(LINE)


if __name__ == "__main__":
    main()
