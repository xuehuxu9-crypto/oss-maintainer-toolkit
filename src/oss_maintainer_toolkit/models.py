from dataclasses import dataclass
from enum import Enum


class TriageLabel(str, Enum):
    BUG = "bug"
    FEATURE = "feature"
    DOCUMENTATION = "documentation"
    SECURITY = "security"
    QUESTION = "question"
    MAINTENANCE = "maintenance"


@dataclass(frozen=True)
class TriageResult:
    label: TriageLabel
    confidence: float
    rationale: str
    suggested_reply: str


@dataclass(frozen=True)
class PullRequestSummary:
    title: str
    risk: str
    summary: str
    review_checklist: list[str]
