from .models import Lead, ScoreResult


def score_lead(lead: Lead) -> ScoreResult:
    score = 0
    explanations: list[str] = []

    if lead.source.lower() == "referral":
        score += 25
        explanations.append("referral source")
    elif lead.source.lower() in {"paid", "partner"}:
        score += 15
        explanations.append("high-intent acquisition source")
    else:
        score += 8
        explanations.append("organic or low-cost source")

    if lead.budget >= 10000:
        score += 25
        explanations.append("budget above target threshold")
    elif lead.budget >= 2500:
        score += 15
        explanations.append("budget has expansion potential")
    else:
        score += 5
        explanations.append("limited declared budget")

    urgency = lead.urgency.lower()
    if urgency == "high":
        score += 25
        explanations.append("high urgency")
    elif urgency == "medium":
        score += 15
        explanations.append("medium urgency")
    else:
        score += 5
        explanations.append("low urgency")

    if lead.engagement >= 8:
        score += 15
        explanations.append("strong engagement")
    elif lead.engagement >= 4:
        score += 10
        explanations.append("moderate engagement")
    else:
        score += 3
        explanations.append("low engagement")

    if lead.company_size >= 50:
        score += 10
        explanations.append("company size matches target segment")

    score = min(score, 100)
    priority = _priority(score)
    return ScoreResult(
        email=lead.email,
        score=score,
        priority=priority,
        recommended_action=_recommended_action(priority),
        explanations=explanations,
    )


def _priority(score: int) -> str:
    if score >= 80:
        return "hot"
    if score >= 45:
        return "warm"
    return "cold"


def _recommended_action(priority: str) -> str:
    return {
        "hot": "call_now",
        "warm": "nurture",
        "cold": "request_missing_data",
    }[priority]
