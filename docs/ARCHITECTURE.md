# Architecture

## Current foundation
The 0.1 foundation has a deliberately small execution surface:
1. Typer CLI parses local scan and report requests.
2. The scanner walks supported source extensions, skips common generated/dependency directories, reads bounded UTF-8 text, and applies deterministic regular-expression rules.
3. Findings are normalized into a shared dataclass.
4. The terminal renderer or JSON serializer presents candidate findings.

No target code is imported or executed. No network client is included in the scan path.

## Planned components
- **Controller:** configuration, authorization, budgets, cancellation and audit trail.
- **Discovery:** language/framework/project metadata detection.
- **Agents:** recon, code, API, web, auth, dependency, validation and remediation specialists.
- **Orchestrator:** schedules work and mediates all agent requests through policy.
- **Execution engine:** isolated Docker/VM runners with resource and network restrictions.
- **Evidence store:** immutable request/response/log artifacts with redaction.
- **Reporting:** HTML, JSON and SARIF, plus baseline/regression support.
- **Integrations:** GitHub Actions and developer workflows.

## Trust boundaries
LLM output is untrusted data. Agents must not execute shell commands directly. They may propose typed test plans; deterministic policy code validates target, method, payload class, request budget and permissions before a restricted runner acts. Secrets must never be mounted into target containers or exposed to prompts.

Docker alone is not treated as a perfect security boundary. Planned defaults include rootless execution, no privileged mode, no host Docker socket, read-only mounts where possible, isolated networks, CPU/memory/time limits, and optional VM isolation for untrusted workloads.

## Remote authorization
Remote active testing is not implemented. Before introduction, each engagement must carry explicit authorization, allowed hosts and paths, exclusions, time window, rate limits, contact/owner, and permitted test classes. Redirects and DNS resolution must be checked against scope at every hop. Non-destructive tests are the default and all actions are auditable.
