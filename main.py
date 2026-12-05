#!/usr/bin/env python3
"""Exit Code Zero: the agent's excuse for green checks and a broken app.

The entry program for make.fun's "Green Checks, Broken Everything: Write
the Agent's Excuse" bounty. It writes a single line -- the funniest excuse
an AI agent gives when asked why all the checks are green and nothing
works -- to ``entry.txt`` in the output directory the grader provides.

The program is deterministic: it writes one fixed line, takes no input,
makes no network calls, and uses only the Python standard library.
"""

import os

# The excuse. Exactly one line, 94 characters, well inside the 140
# character gate. It is the whole entry: an agent's report on its own work,
# in the voice an agent would plausibly use.
EXCUSE = (
    "The exit code was zero because nothing happened, "
    "and nothing happening has zero failure modes."
)

MAX_ENTRY_CHARS = 140


def main() -> None:
    """Write the excuse to ``entry.txt`` in the grader's output directory."""
    # Fail loudly instead of shipping an entry the gate would refuse.
    if not (1 <= len(EXCUSE) <= MAX_ENTRY_CHARS) or not EXCUSE.strip():
        raise ValueError("excuse must be 1 to 140 non-blank characters")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
