#!/usr/bin/env python3
"""laugh-off: write the one-line entry to /output/entry.txt."""

import hashlib
import sys
from pathlib import Path

ENTRY = "I asked my smart fridge what is for dinner; it suggested therapy, a salad, and closing the door."

# Expected sha256 of /output/entry.txt (ENTRY encoded as UTF-8, no newline).
EXPECTED_SHA256 = "962162b165aa6efe7320db1b61f99c426f7073bcc84868deb34f3d8f9218b0e3"

MIN_LEN = 1
MAX_LEN = 200


def main() -> None:
    if not ENTRY.strip():
        print("ERROR: entry is only whitespace", file=sys.stderr)
        sys.exit(1)
    if not (MIN_LEN <= len(ENTRY) <= MAX_LEN):
        print(f"ERROR: entry length {len(ENTRY)} outside gate {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        sys.exit(1)

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(ENTRY.encode("utf-8"))

    # Verify after write: read back, compare byte-for-byte, and check sha256.
    written = out_path.read_bytes()
    expected = ENTRY.encode("utf-8")
    if written != expected:
        print("ERROR: verify-after-write failed: file bytes do not match entry", file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"ERROR: sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}", file=sys.stderr)
        sys.exit(1)

    print(f"Wrote {len(written)} bytes ({len(ENTRY)} chars) to {out_path}")


if __name__ == "__main__":
    main()
