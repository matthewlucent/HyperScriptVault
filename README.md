# NightShift Beacon

_NightShift Beacon_ is my solo utilities dashboard that keeps one foot in web2 operational habits and the other in emerging web3 tooling. It is meant to be a private night-owl workspace where I can track idea seeds, launch tasks, and log signals for both traditional and blockchain-driven helpers.

## Vision
- Capture insights from day jobs and side projects without overwhelming the day planner.
- Give a single-pane view of active utilities (scripts, bots, watchers) across both web2 and web3 stacks.
- Store notes, guiding principles, and async progress so that each after-hours session has a clear starting point.

## Pillars
### Web2 Helpers
- Command snippets that recombine API keys, scraping hints, and automation hooks.
- Exposure tracking tools for curated RSS sources and microservices I watch manually.

### Web3 Helpers
- Wallet event lister and gas memo board that spits out reminders when I last poked each chain.
- A pseudo-broker note tracker for trades, token swaps, and yield comparisons I plan to monitor.

## Components
- **Beacon Core**: Light CLI utility that mixes calendar markers, serverless notes, and asset status kiosks.
- **Signal Deck**: Quick markdown/JSON exports for the hush scripts I run during nights off.
- **Integrator**: Bridges between a couple of small web2 dashboards and relay endpoints I might spin up in the future.

## Rhythm
1. Sketch a quick idea or script addition every evening.
2. Log what changed into the Beacon CLI or docs folder.
3. Commit once a meaningful chunk is ready—think of these as micro-project releases.

## Upcoming Milestones
- Nightly notes ingestion adapter (Week 1).
- Mixed web2/web3 signal summary report (Week 2).
- Support scripts for memos and reminder payloads (Week 3).

## Notes
All work in this repo is offline-friendly. I document as I go and push little bites to mimic a real personal project timeline.

## Getting Started
1. Clone the repo and install any minimal dependencies (just Python standard library for now).
2. Open `docs/notes.md` to catch up on my latest ideas before touching the scripts.
3. Run `python -m src.beacon summary` to see the quick flashlight overview, then lean on `summary` or `list` modes as needed.

## Running the Scripts
- `python scripts/signal_report.py` rewrites `assets/signal-summary.md` for manual consumption.
- `python scripts/nightly_entry.py` appends a short note to the nightly notebook when I want to capture a stray thought.
- Later I plan to add a helper that syncs the CLI output to the mock UI in `assets/dashboard-brief.html`.
