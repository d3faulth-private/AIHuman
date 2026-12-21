# AIHuman

**Autonomous AI Application Security & Exploit Validation Framework**

AIHuman is an open-source, developer-first application security testing framework. It combines deterministic security checks with pluggable AI analysis and a policy-controlled validation architecture. Its goal is useful, reproducible findings—not confident-sounding guesses.

> **Status: 0.1 foundation.** This first milestone provides a Python CLI, safe local source scanning, JSON reporting, configuration initialization, and provider interfaces. Dynamic testing, exploit validation, remote targets, and CI integrations are planned, not yet implemented.

## Principles
- Authorization first: remote testing is disabled until explicit authorization and scope controls exist.
- Safe by default: the initial scanner reads source files; it does not execute target code or send network requests.
- Evidence over assertion: findings include rule IDs, file locations, and evidence snippets.
- Deterministic baseline: checks work without an LLM or API key.
- Honest confidence: static matches are candidates, not proof of exploitability.

## Quick start
Python 3.12+ is recommended.

```bash
python -m pip install -e ".[dev]"
aihuman init
aihuman scan ./your-project
aihuman scan ./your-project --format json --output report.json
aihuman --help
```

Install after publishing: `pipx install aihuman` or `uv tool install aihuman`.

## Initial checks
- Heuristic hard-coded credential/token patterns
- Python `eval` / `exec`
- Python subprocess calls with `shell=True`
- Potential unsafe `pickle.loads` deserialization

These checks can produce false positives and miss issues. Review every result.

## Roadmap
1. 0.1 Core: CLI, config, deterministic local checks, JSON output.
2. 0.2 Isolation: rootless Docker sandbox and project discovery.
3. 0.3 Analysis: static, dependency, API and web checks.
4. 0.4 Agents: policy-mediated specialist agents and provider adapters.
5. 0.5 Validation: controlled, non-destructive validation and evidence.
6. 0.6 Remediation: fix guidance and regression verification.
7. 0.7 CI: GitHub Actions, SARIF and baseline comparison.
8. 1.0 Stable release after security review.

## Safety and scope
The initial version supports **local, read-only source analysis only**. It does not scan URLs, exploit services, brute-force credentials, or execute application code. Future remote testing must require documented authorization, explicit host/path scope, rate limits, exclusions, audit logs, and safe test policies. Never test systems without permission.

See [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## License
Apache-2.0. Created by **D3FAULTH**.
