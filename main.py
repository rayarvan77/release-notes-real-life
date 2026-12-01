#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (at most 160 characters)
for an everyday habit / minor life bug to /output/entry.txt.
Python 3.13, standard library only. Deterministic: same line every run.

The line: the 3 a.m. wake-up, filed as a shipped fix with a known
issue attached. The joke's punch sits last ("Won't fix"), in flat
release-note voice — the bug is not the waking up, it is the brain
opening every tab at once, and nobody is patching that.
"""

import os

ENTRY = (
    "v2.3.1 \u2014 Fixed: the 3 a.m. wake-up no longer triggers a full review "
    "of every life choice. Known issue: brain still opens all tabs at "
    "once. Won't fix."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 160, f"entry is {len(line)} chars, over the 160 cap"
    assert line.strip() == line, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
