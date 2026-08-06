from pathlib import Path

import pytest

from app.report import build_summary, load_pull_requests

SAMPLE_RECORDS = [
    {
        "pr_id": 101,
        "created_at": "2026-07-01T09:00:00",
        "first_review_at": "2026-07-01T13:30:00",
        "production_defects": 0,
        "total_defects": 4,
    },
    {
        "pr_id": 102,
        "created_at": "2026-07-02T10:00:00",
        "first_review_at": "2026-07-03T10:00:00",
        "production_defects": 1,
        "total_defects": 6,
    },
]


def test_build_summary() -> None:
    summary = build_summary(SAMPLE_RECORDS)
    assert summary == {
        "pull_requests": 2,
        "average_review_turnaround_hours": 14.25,
        "defect_escape_rate_percent": 10.0,
    }


def test_build_summary_rejects_empty_records() -> None:
    with pytest.raises(ValueError):
        build_summary([])


def test_load_pull_requests(tmp_path: Path) -> None:
    data_path = tmp_path / "prs.json"
    data_path.write_text("[]", encoding="utf-8")
    assert load_pull_requests(data_path) == []
