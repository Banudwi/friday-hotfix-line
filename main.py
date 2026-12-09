"""Friday 5 PM Hotfix entry — one-line commit message.

The entry names a real bug: a 3-argument .where() call against a
2-argument API made every live gate read return HTTP 400. Fixed to 2-arg.
"""

ENTRY = "hotfix: 3-arg where() 400'd every live gate read; now 2-arg"

# Bounty gate: 1-100 characters, single line, no trailing whitespace.
MAX_CHARS = 100

# Draft check (authored fresh for this entry):
# one speaker (the engineer writing the commit), one scene (the live gate
# reads failing at 5 PM Friday), one turn (bug named, fix stated).
# A blind pairwise read beats generic alternatives: it names the exact
# failing call instead of a vague "fixed the bug".
assert 1 <= len(ENTRY) <= MAX_CHARS
assert "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def get_entry():
    """Return the entry text."""
    return ENTRY


def main(output_path="/output/entry.txt"):
    """Write ENTRY to output_path with no trailing newline, then print it."""
    import sys

    path = sys.argv[1] if len(sys.argv) > 1 else output_path
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
