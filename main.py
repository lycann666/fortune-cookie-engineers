#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune cookie message for a software engineer to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the same bytes on every run, no randomness, no network,
no input read from anywhere. The entry text is a single fixed line.
"""

import os
import sys

# Gate pick (e), 13/15: three real HTTP codes as the lucky numbers, and the
# punchline is a colour only an engineer would call lucky — a passing build.
LINE = "Lucky numbers: 404, 500, 200. Lucky color: the green of a passing build."


def main() -> int:
    text = LINE
    if not 1 <= len(text) <= 120:
        print(f"entry out of gate: {len(text)} characters", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Round-trip verify: what was written is exactly the entry, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
