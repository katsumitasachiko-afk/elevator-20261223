#!/usr/bin/env python3
"""Write the elevator excuse entry to $MAKEFUN_OUTPUT_DIR/entry.txt"""

import os
import sys
import pathlib

ENTRY = "I stopped between floors 3 and 4 because you brought ripe durian for 6 mornings; now my doors gape wide, and I refuse to move."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
out_path = pathlib.Path(output_dir)
out_path.mkdir(parents=True, exist_ok=True)

entry_path = out_path / "entry.txt"
entry_path.write_text(ENTRY + "\n", encoding="utf-8")

os.chmod(entry_path, 0o644)

# Assert ASCII only
assert ENTRY.isascii(), "Entry must be ASCII only"

# Assert length 120-132 inclusive, including trailing LF
actual = len((ENTRY + "\n").encode("utf-8"))
assert 120 <= actual <= 132, f"Length {actual} not in 120-132"

# Assert one line + one trailing LF (no embedded newlines)
assert "\n" not in ENTRY, "Entry must be one line without internal newline"
assert ENTRY.endswith("."), "Entry must end with a period"
assert (ENTRY + "\n").count("\n") == 1, "Entry must have exactly one trailing LF"

# Print char count for verification
print(actual)
