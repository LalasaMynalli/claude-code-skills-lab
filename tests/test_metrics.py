from datetime import datetime

import pytest

from app.metrics import average, defect_escape_rate, review_turnaround_hours


def test_review_turnaround_hours() -> None:
    created = datetime.fromisoformat("2026-07-01T09:00:00")
    reviewed = datetime.fromisoformat("2026-07-01T13:30:00")
    assert review_turnaround_hours(created, reviewed) == 4.5


def test_defect_escape_rate() -> None:
    assert defect_escape_rate(2, 20) == 10.0


def test_zero_defects_has_zero_escape_rate() -> None:
    assert defect_escape_rate(0, 0) == 0.0


def test_average() -> None:
    assert average([2.0, 4.0, 6.0]) == 4.0


def test_average_rejects_empty_input() -> None:
    with pytest.raises(ValueError):
        average([])
