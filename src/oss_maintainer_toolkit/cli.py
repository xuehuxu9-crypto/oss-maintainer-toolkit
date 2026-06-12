from __future__ import annotations

import argparse
import json
import sys

from .release import draft_changelog
from .review import summarize_pr
from .triage import triage_issue


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="omt", description="Open-source maintainer workflow helpers.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    triage_parser = subparsers.add_parser("triage", help="Classify an issue or support request.")
    triage_parser.add_argument("text", help="Issue title/body text.")

    pr_parser = subparsers.add_parser("pr-summary", help="Draft a pull request review summary.")
    pr_parser.add_argument("title", help="Pull request title.")
    pr_parser.add_argument("--body", default="", help="Pull request body.")
    pr_parser.add_argument("--file", action="append", default=[], help="Changed file path. Repeat as needed.")

    changelog_parser = subparsers.add_parser("changelog", help="Draft changelog sections from commit messages.")
    changelog_parser.add_argument("commit", nargs="+", help="Commit message. Repeat as needed.")

    args = parser.parse_args(argv)

    if args.command == "triage":
        result = triage_issue(args.text)
        print(json.dumps(result.__dict__ | {"label": result.label.value}, ensure_ascii=False, indent=2))
        return 0

    if args.command == "pr-summary":
        result = summarize_pr(args.title, args.body, args.file)
        print(json.dumps(result.__dict__, ensure_ascii=False, indent=2))
        return 0

    if args.command == "changelog":
        sys.stdout.write(draft_changelog(args.commit))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
