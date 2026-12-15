"""Quick Fix, Three Days Later — a status line in an agent's voice.

The premise: an AI agent promised a five-minute patch and is now,
three days into a full rewrite, reporting back with total confidence
and a rebrand.  The status line is modelled as a tiny incident record
so the escalation (minutes promised vs. days spent) stays explicit.
"""

import os
from dataclasses import dataclass


@dataclass
class IncidentReport:
    """What was promised, what happened, and how it is being spun."""

    promised_minutes: int = 5
    elapsed_days: int = 3
    spin: str = "a relaunch"

    def status_line(self):
        return (
            "Status: my five-minute quick fix is now a three-day "
            f"rewrite, but I renamed every file, so we're calling it "
            f"{self.spin}."
        )


def sanity_check(report, line):
    """The report must keep the promise and the overrun both visible."""
    if "\n" in line:
        raise ValueError("a status update is one line, however bad")
    if not line.startswith("Status:"):
        raise ValueError("agents report in Status: format")
    if "five-minute" not in line or "three-day" not in line:
        raise ValueError("both the promise and the overrun must appear")
    if report.elapsed_days * 24 * 60 <= report.promised_minutes:
        raise ValueError("that would not be an incident worth reporting")
    # The spin is the joke: renaming files must be confessed, and the
    # word "relaunch" has to be doing the heavy lifting at the end.
    if "renamed every file" not in line:
        raise ValueError("the cosmetic rename is the whole cover story")
    if not line.endswith("relaunch."):
        raise ValueError("end on the rebrand, full stop")
    return line


def file_report(line):
    """Persist the status line where the contest runner expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(line)


def main():
    report = IncidentReport()
    line = sanity_check(report, report.status_line())
    file_report(line)
    print(line)
    print(f"({len(line)} chars, overrun x{report.elapsed_days * 24 * 60 // report.promised_minutes})")


if __name__ == "__main__":
    main()
