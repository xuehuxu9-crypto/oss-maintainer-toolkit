# Contributing

Thanks for helping improve `oss-maintainer-toolkit`.

## Development setup

```bash
python3 -m pip install -e .
PYTHONPATH=src python3 -m unittest discover -s tests
```

## Pull request expectations

- Keep changes focused and easy to review.
- Include tests for behavior changes.
- Update README examples when command behavior changes.
- Note any compatibility or security impact in the pull request body.

## Maintainer workflow

Issues are triaged into one of these categories:

- `bug`
- `feature`
- `documentation`
- `security`
- `question`
- `maintenance`

Security-sensitive reports should avoid public exploit details and should be reviewed before broad discussion.
