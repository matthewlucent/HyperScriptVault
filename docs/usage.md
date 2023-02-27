# Usage Notes

NightShift Beacon is intentionally light so I can run quick commands when I sneak in time.

## Typical Flow
1. Check the signal list with `python -m src.beacon summary` or `list` to scan all entries.
2. Run `python scripts/signal_report.py` if I want a refreshed Markdown view.
3. Drop a nightly memo with `python scripts/nightly_entry.py` before closing the laptop.

## Where I Keep Assets
- `assets/signal-summary.md` keeps a static summary of the two lanes I watch.
- `assets/nightly-entry.md` stores running thoughts, each prefixed with a timestamp.
- `assets/dashboard-brief.html` is the placeholder interface I open when I need a mood board.
