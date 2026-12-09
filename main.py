#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule to /output/entry.txt: a single sentence, under
200 characters, that names a real trap (flaky state you cannot reproduce)
and hands over a move a developer can use the same day.
"""

import os

RULE = "A bug that vanishes on rerun was healed by its own first run: list what that run wrote (DB rows, cache keys, temp files, tokens), undo those writes, and it fails on demand again."


def main() -> None:
    # Self-check the gate before writing: one sentence, 1-200 chars.
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} chars"
    assert RULE.endswith("."), "must end with a period"
    assert "\n" not in RULE, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the rule exactly, with no trailing newline: the gate counts
    # characters, and a fixed string keeps every run byte-identical.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)
    print(path)


if __name__ == "__main__":
    main()
