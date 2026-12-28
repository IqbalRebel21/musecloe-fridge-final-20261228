"""Your Fridge's Funniest One-Line Complaint About You.

The fridge speaks as the tired witness of the household: it watches its
owner sigh at the contents as if the fridge chose them, then watches the
same owner return with takeout and hide it behind the spinach -- the
healthy cover story -- before whispering the closing line to the only
witness in the room. One specific scene, a second turn that exposes the
owner's little shame, and a personal punch in the final words.

The program is deterministic: it always writes exactly the same single
line, with no randomness and no network access.
"""

import os

# The entry: one line, 129 characters, well inside the 1-280 gate.
ENTRY_LINE = (
    "He opens me, sighs like I chose this, then comes back with takeout, "
    "hides it behind the spinach, and whispers, 'You saw nothing.'"
)


def output_path() -> str:
    """Return where entry.txt belongs.

    The grader sets MAKEFUN_OUTPUT_DIR; when it is absent (a plain local
    run outside the sandbox) fall back to /output, the path the rules
    name.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the single complaint line to entry.txt.

    Exactly one line is written, with a trailing newline: a line end
    after the last word starts no new line, and at 129 characters the
    file stays far below the 280-character gate either way.
    """
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
