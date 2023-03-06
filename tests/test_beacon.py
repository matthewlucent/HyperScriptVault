from pathlib import Path

from src.beacon import describe_busy_items, summarize

EXAMPLE = [
    {"name": "Test Signal", "board": "web2", "status": "live", "hint": "test hint", "last_touched": "2023-01-01"}
]


def test_summarize_contains_web2():
    result = summarize(EXAMPLE)
    assert "web2" in result.lower()
    assert "test signal" not in result.lower()


def test_describe_busy_items_has_hint():
    lines = describe_busy_items(EXAMPLE)
    assert lines
    assert "test hint" in lines[0]
