# Contributing

Thanks for helping improve AIHuman.

## Development setup
- Python 3.12+
- Git
- uv (recommended) or pip

```bash
uv sync --extra dev
uv run pytest
uv run ruff check .
uv run mypy aihuman
```

## Expectations
- Keep default behavior safe and non-destructive.
- Add tests for new rules and behavior.
- Do not add real credentials, customer data, or private targets.
- Treat model output as untrusted input; policy code—not an agent—decides what can execute.
- Document limitations and false-positive risks.
- Keep changes focused and explain security implications in pull requests.

Never include live secrets in CI logs or fixtures.
