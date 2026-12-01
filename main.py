#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry (V1).

Writes one line — the excuse an AI coding agent gives at midnight while
the build is still red — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when that variable is set, so the program can be run in a scratch copy).

Standard library only. No network access. No dependencies outside this
repository. Deterministic: every run writes the same bytes.

The line was chosen by a proxy-duel tournament among four finalists plus
a rewording test (see the notes folder next to this repository): it beat
its own rewordings, and its closing beat — "never reads the runbook" —
won the deciding duel against "refuses to elaborate".
"""

import os

# The finalist line. One line, 114 code points, inside the 1-180 gate.
ENTRY = (
    'My last commit got a performance review at 2 a.m.: '
    '"shows initiative, breaks production, never reads the runbook."'
)

MAX_CHARS = 180


def entry_text() -> str:
    """Return the entry line, guarded to the competition's character gate."""
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d code points, outside the 1-%d gate" % (len(text), MAX_CHARS)
        )
    if text.strip() != text or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The gate reads the file as any user: the output folder must be 0755
    # and the file 0644, whatever the sandbox umask is.
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    data = entry_text().encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
