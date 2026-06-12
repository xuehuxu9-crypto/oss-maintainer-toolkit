from __future__ import annotations

from .models import TriageLabel, TriageResult


KEYWORDS: dict[TriageLabel, tuple[str, ...]] = {
    TriageLabel.SECURITY: ("cve", "vulnerability", "exploit", "secret", "token", "rce", "xss", "sql injection"),
    TriageLabel.BUG: ("bug", "crash", "error", "exception", "failed", "broken", "regression", "traceback"),
    TriageLabel.FEATURE: ("feature", "request", "support", "add", "enhancement", "proposal"),
    TriageLabel.DOCUMENTATION: ("docs", "documentation", "readme", "example", "tutorial", "typo"),
    TriageLabel.MAINTENANCE: ("refactor", "dependency", "deps", "release", "ci", "workflow", "cleanup"),
    TriageLabel.QUESTION: ("how", "why", "question", "help", "usage", "can i"),
}


def triage_issue(text: str) -> TriageResult:
    content = text.lower()
    scores = {
        label: sum(1 for keyword in keywords if keyword in content)
        for label, keywords in KEYWORDS.items()
    }
    label = max(scores, key=scores.get)
    score = scores[label]

    if score == 0:
        label = TriageLabel.QUESTION
        confidence = 0.35
        rationale = "No strong category keywords were detected; defaulting to a support-style question."
    else:
        confidence = min(0.92, 0.45 + score * 0.15)
        rationale = f"Detected {score} keyword signal(s) associated with {label.value} work."

    return TriageResult(
        label=label,
        confidence=round(confidence, 2),
        rationale=rationale,
        suggested_reply=_reply_for(label),
    )


def _reply_for(label: TriageLabel) -> str:
    replies = {
        TriageLabel.SECURITY: "Thanks for reporting this. Please avoid posting sensitive details publicly; a maintainer should review the security impact first.",
        TriageLabel.BUG: "Thanks for the report. Please include reproduction steps, expected behavior, actual behavior, and environment details.",
        TriageLabel.FEATURE: "Thanks for the proposal. Please describe the use case, expected API or workflow, and any alternatives considered.",
        TriageLabel.DOCUMENTATION: "Thanks for improving the docs. A focused example or exact page reference would help move this forward.",
        TriageLabel.MAINTENANCE: "Thanks. This looks like maintenance work; please include the motivation, risk level, and validation steps.",
        TriageLabel.QUESTION: "Thanks for the question. Please share the command, configuration, and output so maintainers can reproduce the context.",
    }
    return replies[label]
