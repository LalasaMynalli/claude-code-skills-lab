from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from app.metrics import defect_escape_rate, review_turnaround_hours


def load_pull_requests(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))


def build_summary(records: list[dict]) -> dict:
    turnaround = []
    production_defects = 0
    total_defects = 0

    for record in records:
        created = datetime.fromisoformat(record["created_at"])
        reviewed = datetime.fromisoformat(record["first_review_at"])
        turnaround.append(review_turnaround_hours(created, reviewed))
        production_defects += record["production_defects"]
        total_defects += record["total_defects"]

    return {
        "pull_requests": len(records),
        "average_review_turnaround_hours": round(sum(turnaround) / len(turnaround), 2),
        "defect_escape_rate_percent": defect_escape_rate(
            production_defects, total_defects
        ),
    }


if __name__ == "__main__":
    data_path = Path("sample_data/pull_requests.json")
    print(json.dumps(build_summary(load_pull_requests(data_path)), indent=2))
