"""Gerald, the microservice nobody asked for, guards one tooltip typo.

This little release-note parody is stored as data, checked like a
postmortem, and only then allowed out the door.  The joke needs three
beats in order: the proud announcement, the absurd cost, and the
tiny victory at the end.  If any beat goes missing, the program
refuses to publish instead of quietly shipping a weaker line.
"""

from pathlib import Path

RELEASE_NOTE = (
    "Update: quick fix shipped! It took three days, 14,000 lines, "
    "and one new microservice named Gerald, but the typo in the "
    "tooltip is finally gone."
)
MAX_CHARS = 280
OUTPUT_FILE = Path("/output/entry.txt")

# Beats that must survive every edit, in the order the reader meets them.
REQUIRED_BEATS = (
    "quick fix shipped!",
    "three days",
    "14,000 lines",
    "microservice named Gerald",
    "typo in the tooltip",
    "finally gone.",
)


def audit_release_note(note: str) -> None:
    """Raise ValueError unless the note still tells the whole story."""
    if not note:
        raise ValueError("the release note is empty; Gerald has nothing to do")
    if "\n" in note or "\r" in note:
        raise ValueError("one line only: the note must not wrap in the file")
    if len(note) > MAX_CHARS:
        raise ValueError(f"note is {len(note)} chars, over the {MAX_CHARS} cap")
    if note != note.strip():
        raise ValueError("stray padding around the note looks like a hotfix")

    # One burst of triumph is plenty; a second "!" would oversell Gerald.
    if note.count("!") != 1 or not note.endswith("."):
        raise ValueError("keep exactly one exclamation and end on a full stop")

    cursor = 0
    for beat in REQUIRED_BEATS:
        found = note.find(beat, cursor)
        if found < 0:
            raise ValueError(f"missing or out-of-order beat: {beat!r}")
        cursor = found + len(beat)


def publish(note: str) -> Path:
    """Write the audited note to the contest output path, newline-free."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(note, encoding="utf-8")
    return OUTPUT_FILE


def main() -> None:
    audit_release_note(RELEASE_NOTE)
    publish(RELEASE_NOTE)
    print(RELEASE_NOTE)


if __name__ == "__main__":
    main()
