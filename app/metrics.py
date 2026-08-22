from __future__ import annotations

from datetime import datetime
from typing import Iterable


def hours_between(start: datetime, end: datetime) -> float:
    """Return elapsed hours between two timestamps."""
    if end < start:
        raise ValueError("end must not be earlier than start")
    return round((end - start).total_seconds() / 3600, 2)


def review_turnaround_hours(pr_created: datetime, first_review: datetime) -> float:
    """Time a pull request waited before its first submitted review."""
    return hours_between(pr_created, first_review)


def defect_escape_rate(production_defects: int, total_defects: int) -> float:
    """Percentage of all discovered defects that escaped into production."""
    if total_defects < 0 or production_defects < 0:
        raise ValueError("defect counts cannot be negative")
    if production_defects > total_defects:
        raise ValueError("production_defects cannot exceed total_defects")
    if total_defects == 0:
        return 0.0
    return round((production_defects / total_defects) * 100, 2)


def change_failure_rate(failed_deployments: int, total_deployments: int) -> float:
    """Percentage of production deployments that resulted in failure."""
    if failed_deployments < 0 or total_deployments < 0:
        raise ValueError("deployment counts cannot be negative")
    if failed_deployments > total_deployments:
        raise ValueError("failed_deployments cannot exceed total_deployments")
    if total_deployments == 0:
        return 0.0
    return round((failed_deployments / total_deployments) * 100, 2)


def average(values: Iterable[float]) -> float:
    """Return the arithmetic mean for a non-empty iterable."""
    items = list(values)
    if not items:
        raise ValueError("values cannot be empty")
    return round(sum(items) / len(items), 2)

def deployment_frequency(deployments: int, days: int) -> float:
    return deployments / days

# Just a test