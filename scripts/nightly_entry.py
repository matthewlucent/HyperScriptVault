"""Small helper to append a quick note to the Beacon notebook."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Iterable

NOTEBOOK = Path(__file__).resolve().parents[1] / "assets" / "nightly-entry.md"


def pretty_stamp(now: datetime | None = None) -> str:
    now = now or datetime.utcnow()
    return now.strftime("%Y-%m-%d %H:%M UTC")


def entry_lines(lines: Iterable[str], author: str = "me") -> str:
    header = f"### Note {pretty_stamp()}"
    body = "\n".join(lines)
    return f"{header}\n{body}\n"


def append_note(notes: Iterable[str]) -> None:
    NOTEBOOK.parent.mkdir(parents=True, exist_ok=True)
    notebook = NOTEBOOK.read_text(encoding="utf-8") if NOTEBOOK.exists() else ""
    notebook += entry_lines(notes)
    NOTEBOOK.write_text(notebook, encoding="utf-8")


def main() -> None:
    append_note(["Captured an idea for a web3 gas memo board.", "Need to wire the CLI printout into the mock UI."])


if __name__ == "__main__":
    main()
