"""NightShift Beacon core helpers."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_DATA = BASE_DIR / "data" / "signal_map.json"


def load_signals(path: Path | str | None = None) -> list[dict[str, Any]]:
    target = Path(path) if path else DEFAULT_DATA
    if not target.exists():
        return []
    with target.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def summarize(signals: list[dict[str, Any]]) -> str:
    if not signals:
        return "No signals yet."
    total = len(signals)
    web3_count = sum(1 for item in signals if item.get("board") == "web3")
    live_markers = [item for item in signals if item.get("status") == "live"]
    summary = [
        f"Tracked helpers: {total}",
        f"Web3-focused markers: {web3_count}",
        f"Live reminders: {len(live_markers)}",
    ]
    return " | ".join(summary)


def describe_busy_items(signals: list[dict[str, Any]]) -> list[str]:
    result = []
    for item in signals:
        hint = item.get("hint") or "no hint"
        status = item.get("status", "idle")
        when = item.get("last_touched", "unknown time")
        result.append(f"{item['name']} ({status}) — {hint} — {when}")
    return result


def build_cli() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="NightShift Beacon quick review",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("mode", nargs="?", default="summary", choices=["summary", "list"], help="View mode")
    parser.add_argument("--data", help="Path to custom signal map JSON")
    return parser


def main() -> None:
    parser = build_cli()
    args = parser.parse_args()

    signals = load_signals(args.data)

    if args.mode == "summary":
        print(summarize(signals))
    else:
        for line in describe_busy_items(signals):
            print(line)


if __name__ == "__main__":
    main()
