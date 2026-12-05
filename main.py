"""Bitcoin Price Tomorrow: One Number, One Reason — make.fun entry.

Writes one short call to entry.txt in MAKEFUN_OUTPUT_DIR (fallback
/output). Stdlib only, no network, fully deterministic: the same bytes
on every run.

The call: $45,250 for the Binance BTC/USDT daily close at 00:00 UTC
on 7 Dec 2026 (the close of the 6 Dec UTC day). The reasoning is one
sentence naming a concrete level, a concrete catalyst and a concrete
pattern — the $40,832 flash-crash low, $3.8B of liquidations flushing
leveraged longs, and an oversold snap-back toward the $45,500 prior
close with RSI near 9 — instead of generic momentum.
"""

import os
import sys

ENTRY = (
    "$45,250. Dead-cat bounce off the $40,832 flash-crash low after "
    "$3.8B of liquidations flushed leveraged longs, snapping back "
    "toward the $45,500 prior close with RSI near 9."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 280:
        sys.exit("entry must be 1-280 characters, got %d" % len(text))
    if not text.startswith("$45,250."):
        sys.exit("entry must open with the one called price")
    if text.count("$") < 1:
        sys.exit("entry must name the called price in USD")
    if "flash-crash low" not in text or "liquidations" not in text:
        sys.exit("entry must name a concrete level and catalyst")
    sentences = text.count(". ") + (1 if text.endswith(".") else 0)
    if sentences > 2:
        # The rules allow one price plus at most two sentences of
        # reasoning. ". " counts sentence breaks; the decimal in
        # "$3.8B" is followed by a digit, not a space, so it is not
        # counted as a break.
        sys.exit("entry must be at most 2 sentences, got %d" % sentences)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
