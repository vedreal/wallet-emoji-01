"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the blood drop, the wallet
bleeding after the 11% crash. No words, no newline, nothing else.

The program is deterministic: same fixed emoji on every run, no network,
no randomness, no clock. It re-reads what it wrote and refuses to exit
cleanly unless the file is exactly one emoji (one code point, 4 bytes).
"""
import os
import sys

EMOJI = "\U0001fa78"  # U+1FA78 BLOOD DROP: the wallet is bleeding today.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != EMOJI.encode("utf-8"):
        print("entry.txt is not exactly one emoji", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
