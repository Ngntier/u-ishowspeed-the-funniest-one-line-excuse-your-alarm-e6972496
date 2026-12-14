"""A tiny confession booth for one very unreliable bedside clock."""

import os
from pathlib import Path


# The defendant speaks for itself; no snooze-button alibi was provided.
CONFESSION = (
    "I pressed my own snooze, borrowed your blanket's confidence, and decided "
    "7:00 deserved a plot twist — even I need nine extra minutes before facing your face."
)


def output_folder() -> Path:
    """Resolve the grader's folder without assuming it already exists."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_the_alibi() -> None:
    """Keep the excuse to one quotable breath, as the court ordered."""
    assert "\n" not in CONFESSION
    assert 1 <= len(CONFESSION) <= 200


def deliver_confession() -> Path:
    check_the_alibi()
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(CONFESSION + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    deliver_confession()
