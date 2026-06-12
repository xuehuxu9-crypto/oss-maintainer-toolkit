from __future__ import annotations


def draft_changelog(commits: list[str]) -> str:
    sections = {"Added": [], "Fixed": [], "Changed": [], "Maintenance": []}
    for commit in commits:
        lower = commit.lower()
        if lower.startswith(("fix", "bug")):
            sections["Fixed"].append(commit)
        elif lower.startswith(("add", "feat", "feature")):
            sections["Added"].append(commit)
        elif lower.startswith(("change", "update", "improve")):
            sections["Changed"].append(commit)
        else:
            sections["Maintenance"].append(commit)

    lines = ["# Changelog Draft", ""]
    for heading, items in sections.items():
        if not items:
            continue
        lines.append(f"## {heading}")
        lines.extend(f"- {item}" for item in items)
        lines.append("")
    return "\n".join(lines).strip() + "\n"
