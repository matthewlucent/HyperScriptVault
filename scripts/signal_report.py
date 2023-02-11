"""Helper that renders markdown summaries of NightShift signals."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "signal_map.json"
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "signal-summary.md"


def load_data(path: Path | None = None) -> list[dict[str, str]]:
    with (path or DATA_FILE).open("r", encoding="utf-8") as fd:
        return json.load(fd)


def format_section(title: str, entries: Iterable[dict[str, str]]) -> str:
    lines = [f"### {title}"]
    for entry in entries:
        lines.append(f"- **{entry['name']}** — {entry.get('hint', 'no hint')} ({entry.get('status', 'unknown')})")
    return "\n".join(lines)


def build_summary(signals: list[dict[str, str]]) -> str:
    if not signals:
        return "## No signals yet"
    web2 = [s for s in signals if s.get("board") == "web2"]
    web3 = [s for s in signals if s.get("board") == "web3"]
    sections = [format_section("Web2 Queue", web2), format_section("Web3 Queue", web3)]
    return "\n\n".join(sections)


def main() -> None:
    data = load_data()
    OUTPUT.write_text(build_summary(data), encoding="utf-8")


if __name__ == "__main__":
    main()
