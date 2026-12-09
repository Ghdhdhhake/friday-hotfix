#!/usr/bin/env python3
"""Friday 5 PM Hotfix — make.fun entry.

The contest asks for the sharpest one-line commit message for a
Friday 5 PM hotfix: one line that tells the whole story of a
production fire — what broke, the fix, and the dread.

The entry below is written as a real commit message would be:
conventional-commit style, a single line, no trailing newline.
It names the incident (Friday's 5 PM deploy charged every checkout
twice and emailed the receipts to strangers), the fix (revert it),
and the fallout (refunds queued, weekend cancelled, lesson
unlearned).

Gate enforced before any file is written: the sealed scorer only
accepts 1 to 600 characters of UTF-8 text, and a commit message is
one line, so the entry must be non-empty, at most 600 characters,
and contain no newline at all. (The requirements file states no
separate text-length check of its own, so the house text-micro
gate — the same 1–600 gate used by the sibling entries — is what
is enforced here, plus the contest's own one-line rule.)

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the Friday 5 PM hotfix commit message.
ENTRY = (
    "hotfix: revert Friday's 5 PM deploy — it charged every checkout "
    "twice and emailed the receipts to strangers; refunds queued, "
    "weekend cancelled, lesson unlearned"
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert ENTRY.strip(), "entry is only white space"
    # A commit message is one line: refuse to ship an entry that
    # wraps, trails a newline, or smuggles in a second line.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\r" not in ENTRY, "entry must not contain a carriage return"
    assert ENTRY == ENTRY.strip(), "entry must not start or end with white space"
    # The message has to read like a commit: a type prefix, the
    # incident, the fix, and the dread — refuse a version that lost one.
    assert ENTRY.startswith("hotfix: revert"), "entry lost its hotfix prefix"
    for fragment in ("charged every checkout twice", "refunds queued", "lesson unlearned"):
        assert fragment in ENTRY, f"entry lost its {fragment!r} fragment"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
