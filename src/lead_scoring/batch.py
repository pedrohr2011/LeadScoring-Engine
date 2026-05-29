import csv
from pathlib import Path

from .models import Lead, ScoreResult
from .scoring import score_lead


def score_csv(path: Path) -> list[ScoreResult]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = csv.DictReader(handle)
        return [score_lead(_lead_from_row(row)) for row in rows]


def _lead_from_row(row: dict[str, str]) -> Lead:
    return Lead(
        email=row["email"],
        company=row["company"],
        source=row.get("source", "organic"),
        budget=float(row.get("budget") or 0),
        urgency=row.get("urgency", "low"),
        engagement=int(row.get("engagement") or 0),
        company_size=int(row.get("company_size") or 0),
    )
