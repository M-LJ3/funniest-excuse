"""A small excuse writer for a one-line joke contest.

This program drops a single funny AI excuse into /output/entry.txt.
"""

from pathlib import Path

EXCUSE_PATH = Path("/output/entry.txt")


def agent_alibi():
    """Return one funny excuse line from an AI agent."""
    return (
        "I tried to multitask, but my second brain filed for "
        "overtime and went on strike."
    )


def confirm_excuse_saved(expected):
    """Make sure the saved excuse is the one we meant to write."""
    stored = EXCUSE_PATH.read_text(encoding="utf-8")
    assert stored == expected


def main():
    line = agent_alibi()
    EXCUSE_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Save the excuse exactly as written, without a trailing newline.
    EXCUSE_PATH.write_text(line, encoding="utf-8")
    # Check the excuse on disk matches the line, character for character.
    confirm_excuse_saved(line)


if __name__ == "__main__":
    main()
