# oss-maintainer-toolkit

A lightweight CLI toolkit for open-source maintainers to automate repeatable issue triage, pull request review notes, changelog drafting, and release workflows.

The project is intentionally small and scriptable. It helps maintainers turn common repository maintenance tasks into repeatable commands that can later be connected to GitHub Actions, scheduled jobs, or AI-assisted review pipelines.

## Why this project exists

Open-source maintainers spend a large amount of time on recurring work:

- classifying incoming issues
- asking for missing reproduction details
- summarizing pull request risk before review
- preparing release notes from commit messages
- keeping templates and project workflows consistent

This repository provides a foundation for those workflows. The current version works offline with deterministic heuristics, and the roadmap includes optional AI-assisted adapters for deeper issue analysis, PR summaries, and release automation.

## Features

- `omt triage` classifies issue text into maintainer-friendly labels.
- `omt pr-summary` drafts a review summary and checklist from PR metadata.
- `omt changelog` groups commit messages into changelog sections.
- GitHub issue templates and pull request templates are included.
- The package is testable locally and designed for GitHub Actions integration.

## Installation

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
```

## Usage

Classify an issue:

```bash
omt triage "The command crashes with a traceback after upgrading"
```

Draft a PR summary:

```bash
omt pr-summary "Update release workflow" --body "Changes CI release automation" --file .github/workflows/release.yml
```

Draft a changelog:

```bash
omt changelog "feat: add triage command" "fix: handle empty issue body"
```

## Roadmap

- Add GitHub API integration for repository issue and PR metadata.
- Add optional OpenAI API adapters for richer issue classification and review notes.
- Add a GitHub Action that comments maintainer summaries on pull requests.
- Add release workflow helpers for changelog validation and version checks.
- Publish packaged releases for easier installation.

## Project status

This project is in early alpha. The current focus is building a small, reliable maintainer workflow toolkit before adding hosted integrations.

## License

MIT
