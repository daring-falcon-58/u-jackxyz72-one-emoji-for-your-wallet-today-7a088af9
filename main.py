#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry program.

Writes exactly one emoji, U+1F921 CLOWN FACE, to /output/entry.txt.
No words, no letters, no numbers, nothing but the one emoji.

Why the clown: the wallet bought the top and now the joke is on me.
The clown face is crypto-trader shorthand for a rekt wallet — the
funniest, most painfully accurate, instantly understood wallet mood
in a 1,379-entry field where the melting-face / money-wings /
headstone clichés are already crowded 12-29 deep. Full scoring of
36 candidates lives in CANDIDATES.md.
"""

import os
from pathlib import Path

EMOJI = "\U0001F921"  # CLOWN FACE
EMOJI_BYTES = EMOJI.encode("utf-8")  # exactly 4 bytes, 1 character

def main() -> None:
    # Empty env var must behave like an unset one (fallback, not a crash).
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    # Write raw bytes: no trailing newline, no platform newline translation,
    # no locale-dependent encoding — the file is exactly the emoji, 4 bytes.
    entry.write_bytes(EMOJI_BYTES)
    # Read back and prove the gate: 1-280 UTF-8 chars, not only whitespace,
    # and exactly one emoji — anything else is a bug, fail loudly.
    written = entry.read_bytes()
    assert written == EMOJI_BYTES, f"entry.txt mismatch: {written!r}"
    assert len(written.decode("utf-8")) == 1, "entry.txt must hold 1 character"
    print(f"wrote {entry}: {EMOJI!r} ({len(written)} bytes, verified)")

if __name__ == "__main__":
    main()
