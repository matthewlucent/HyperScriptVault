"""Utility helpers for NightShift Beacon."""

from __future__ import annotations

from datetime import datetime


def stamp() -> str:
    return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_status(raw: str) -> str:
    normalized = raw.strip().lower()
    if normalized in {"live", "running"}:
        return "live"
    if normalized in {"queued", "paused", "pending"}:
        return "sleeping"
    return "idle"
