#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast — entry program.

Writes the entry image to /output/entry.png. The image is a photograph
of a single-egg breakfast: one crispy-edged fried egg, its yolk just
broken and flowing like lava over a tall dome of golden garlic fried
rice with chili crisp, scallions and sesame, on a dark ceramic plate,
steam rising in warm morning light. One egg, stretched by plain
kitchen ingredients into a generous, memorable plate.

Pure stdlib, deterministic: the program copies the repository's
entry.png byte for byte, after checking it against the pinned
SHA-256 and byte count below. Running it twice produces
byte-identical output.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

# Pinned identity of the entry image (verified in this session).
EXPECTED_SHA256 = "11e1d203af7aab97d90c6edb735954f31183040ed98d4a37cb9d5e9b40c7799d"
EXPECTED_BYTES = 472120

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")


def main() -> int:
    with open(SOURCE, "rb") as f:
        data = f.read()

    if len(data) != EXPECTED_BYTES:
        print(
            "entry.png byte count %d != expected %d"
            % (len(data), EXPECTED_BYTES),
            file=sys.stderr,
        )
        return 1

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            "entry.png sha256 %s != expected %s" % (digest, EXPECTED_SHA256),
            file=sys.stderr,
        )
        return 1

    # The grader mounts the output directory: create it if missing and
    # overwrite inside it, never remove the directory itself.
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)

    print("wrote %s (%d bytes, sha256 %s)" % (OUT_PATH, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
