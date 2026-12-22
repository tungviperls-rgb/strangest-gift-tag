#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to entry.txt.

Gate (kit RULES.txt): UTF-8 text of 1 to 120 characters, not only
white space, at /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output).
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "To: Priya \u2014 a new fern. From: Fern #1, watered twice, "
    "deceased March 3. Tell her what happened."
)
GATE = 120


def check_gate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"entry is {len(text)} characters, gate is {GATE}")
    # The em dash is 3 UTF-8 bytes; keep the byte count inside the gate too
    # so the entry is safe however the scorer measures it.
    if len(text.encode("utf-8")) > GATE:
        raise ValueError(f"entry is {len(text.encode('utf-8'))} bytes, gate is {GATE}")


def main() -> None:
    check_gate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write to a temp file and rename, so a grader never sees a partial entry.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp, target)
    print(ENTRY)


if __name__ == "__main__":
    main()
