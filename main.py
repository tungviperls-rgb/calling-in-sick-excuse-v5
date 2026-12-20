#!/usr/bin/env python3
"""One-line excuse for calling in sick (make.fun text bounty entry).

Writes the single winning line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output) and prints it.
"""

import os

ENTRY = (
    "My toddler handcuffed me to the radiator at 7:05 with toy cuffs; "
    "the key is in her piggy bank, and she's charging a $5 release fee."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 155, f"entry too long: {len(ENTRY)} characters"
    assert len(ENTRY.encode("utf-8")) <= 155, (
        f"entry too long: {len(ENTRY.encode('utf-8'))} bytes"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        tmp_path = os.path.join(out_dir, "entry.txt.tmp")
        final_path = os.path.join(out_dir, "entry.txt")
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
        os.replace(tmp_path, final_path)
        print(ENTRY)


if __name__ == "__main__":
    main()
