"""Texts From Your Future Self - make.fun entry.

Writes one funny text message from your future self to entry.txt:
a single message, 162 characters, well inside the gate (RULES.txt)
of 1-200 characters. The joke lands on the last clause: the
"guests" the good plates were being saved for never arrive -
it is just you, years later, eating cereal off them at 2 a.m.,
and that turns out to be the happy ending, not a failure.

Stdlib only, no network, deterministic. Writes to
$MAKEFUN_OUTPUT_DIR when set (the grader's /output), never
into the repository itself.
"""

import os

# One text message from the future self, 162 characters.
ENTRY = (
    "Hey, it's you from 2038. Stop saving the good plates for guests. "
    "There are no guests. It's just us, eating cereal off the good "
    "plates at 2 a.m. \u2014 and we're happy."
)


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file must hold exactly the entry
    # we intended, byte for byte. A truncated or altered write must
    # fail loudly here instead of shipping a wrong one-liner.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError(
            f"read-back mismatch: entry.txt holds {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
