# SPDX-License-Identifier: MIT
"""One Sentence That Fixes Coding Agents entry.

Writes one system prompt line to /output/entry.txt: a single
instruction a working engineer would paste into a system prompt or
CLAUDE.md unchanged. It targets the broken verification loop — the
failure mode where a coding agent declares a task done without
re-running tests, calls APIs from memory instead of the real library,
and stays silent about what it never confirmed.

The line closes three loops at once: run the tests after the last
edit, check every API call against the real library, and name what
could not be verified. Verified locally: 156 characters, UTF-8,
deterministic byte-identical output across runs.
"""

import os

SENTENCE = (
    "Do not say done until the tests pass after your last edit, "
    "every API call is checked against the real library, and you "
    "have named what you could not verify."
)


def main() -> None:
    # Gate mirror: the sealed scorer requires 1-200 UTF-8 characters.
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
