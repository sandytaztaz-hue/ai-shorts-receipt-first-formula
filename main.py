#!/usr/bin/env python3
"""Write the RECEIPT-FIRST AI Shorts formula to /output/entry.txt.

The entry is one 279-character formula (gate: 1-280 chars, UTF-8) for making
AI Shorts: hook template, caption system, retention beat map and tool chain,
applied beat by beat to the example Short "I Let My AI Farm a Testnet While
I Slept". Written with the standard library only; no network, no input files.
"""

import os
import stat
import sys

# The formula. RECEIPT-FIRST: open on the agent's own log, never the alarm
# shot; the 06:00 alarm is audio only. First line plants the 03:30 quit as
# the open loop; line captions (Anton, lower third) highlight numbers only,
# green/red, because numbers are the proof; the beat ranges apply the example
# beat by beat; re-hooks at 10s and 20s; the ending pays the quit-loop off
# with the balance and asks tomorrow's question instead of looping back.
ENTRY = (
    "RECEIPT:0s log '3 jobs,1 failed';alarm audio. "
    "Line:'It farmed all night\u2014then quit.' "
    "Line caps,2max,low3rd,Anton;$ green/red=$ proof. "
    "0-8 alarm+delta,8-16 02/03:30/05,16-22 fail,"
    "22-30 balance+'twice tomorrow?' "
    "Rehooks 10/20. Kling+TTS1.1x+CapCut 9:16/1.2s. "
    "Next:same log,fail,bet."
)

MAX_CHARS = 280


def check(text):
    """Gate the text the way the competition gate does, before writing."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 0x20 and c not in ("\t",) for c in text):
        raise ValueError("entry holds a control character")
    return text


def main():
    text = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back self-check: the file on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise ValueError("read-back mismatch: entry.txt differs from ENTRY")
    if stat.S_IMODE(os.stat(path).st_mode) != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
