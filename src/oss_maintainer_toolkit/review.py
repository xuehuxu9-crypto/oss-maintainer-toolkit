from __future__ import annotations

from .models import PullRequestSummary


def summarize_pr(title: str, body: str = "", changed_files: list[str] | None = None) -> PullRequestSummary:
    files = changed_files or []
    risk = _risk_level(body, files)
    focus = _focus_area(files)
    summary = f"This PR appears to focus on {focus}. Risk is assessed as {risk.lower()} based on the description and changed paths."
    checklist = [
        "Confirm the change matches the issue or maintainer request.",
        "Verify tests or manual validation cover the affected behavior.",
        "Check documentation, examples, or changelog updates when user-facing behavior changes.",
    ]
    if risk == "High":
        checklist.append("Request extra review for security, migration, or compatibility impact.")

    return PullRequestSummary(title=title, risk=risk, summary=summary, review_checklist=checklist)


def _risk_level(body: str, files: list[str]) -> str:
    text = " ".join([body, *files]).lower()
    high_markers = ("auth", "security", "migration", "database", "breaking", "token", "permission")
    medium_markers = ("api", "config", "workflow", "dependency", "release", "ci")
    if any(marker in text for marker in high_markers):
        return "High"
    if len(files) > 8 or any(marker in text for marker in medium_markers):
        return "Medium"
    return "Low"


def _focus_area(files: list[str]) -> str:
    if not files:
        return "a small code or documentation change"
    if all(path.endswith((".md", ".rst", ".txt")) for path in files):
        return "documentation"
    if any(path.startswith((".github/", "ci/", ".gitlab/")) for path in files):
        return "automation or CI"
    if any("test" in path.lower() for path in files):
        return "test coverage"
    return "source code"
