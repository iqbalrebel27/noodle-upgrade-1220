#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry generator.

Writes a single English sentence (<=180 chars) naming the single best
real-world upgrade for a packet of instant noodles to entry.txt.
Stdlib only, deterministic, never crashes on unwritable paths.

The upgrade: ripe kimchi fried in sesame oil until its edges
caramelize — heat, acid, ferment funk and crunch that turn thin
salty packet broth into a chili-red, restaurant-grade bowl.
"""

import os

# Final entry text (172 characters, one sentence). Embedded as the
# mandatory fallback so the entry is produced even with no other files.
ENTRY_TEXT = (
    "Sizzle chopped ripe kimchi in nutty sesame oil until its edges "
    "caramelize, then fold it through the noodles so the chili-red "
    "broth turns fiery, tangy and funky with crunch."
)


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    # Dedupe while preserving priority order.
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def main():
    text = ENTRY_TEXT.strip()
    # Gate assertions: 1-180 chars, one line, one sentence, non-blank.
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in text
    assert text.endswith(".") and text.count(".") == 1
    payload = text + "\n"
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(payload)
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
