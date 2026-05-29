from dataclasses import dataclass


@dataclass(frozen=True)
class Lead:
    email: str
    company: str
    source: str
    budget: float
    urgency: str
    engagement: int
    company_size: int = 0

    def __post_init__(self):
        if not self.email:
            raise ValueError("email is required")
        if not self.company:
            raise ValueError("company is required")
        if self.engagement < 0 or self.engagement > 10:
            raise ValueError("engagement must be between 0 and 10")


@dataclass(frozen=True)
class ScoreResult:
    email: str
    score: int
    priority: str
    recommended_action: str
    explanations: list[str]
