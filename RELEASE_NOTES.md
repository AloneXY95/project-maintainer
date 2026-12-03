# Project Maintainer v0.1.0 — Initial public release

Project Maintainer is a reusable Agent Skill for keeping AI-driven software, research and automation projects organized, understandable and resumable across sessions.

This first public version maps internal v8.1 to v0.1.0. The eight Skill files are unchanged from the supplied v8.1-based draft.

## Included

- Six composable modes: INIT, RESUME, MAINTAIN, ORGANIZE, CHECKPOINT and AUDIT.
- Adaptive project structure, project-local context recovery, durable decisions and deliverable tracking.
- Optional legacy-project organization with sealed plans, filesystem verification and recovery guidance.
- English and Chinese READMEs, a standard-library Python verifier, existing synthetic tests and selected historical reports.

## Install

Extract the archive and copy the **inner `project-maintainer/` folder** to `~/.agents/skills/project-maintainer/` or `<your-project>/.agents/skills/project-maintainer/`. SKILL.md must be directly inside that folder. Start a new Codex session in the target project and try:

```text
Use $project-maintainer to inspect this project and explain how you would maintain it. Read-only for now.
```

Python 3.9+ is required only for the ORGANIZE verifier. No third-party Python packages are required.

## Validation and limitations

Both included deterministic synthetic suites passed on macOS with Python 3.9.6 during this preparation, including positive migrations, inverse recovery and expected rejection cases. Project-level Skill discovery was verified with Codex CLI. See [validation evidence](docs/validation/README.md) for exact scope and historical Windows reports.

Instructions are primarily Chinese. English prompts were checked for syntax, not systematically evaluated as agent sessions. Other agent platforms and full cross-platform agent workflows are not certified. The verifier checks filesystem evidence; it does not move files, infer semantic ownership, create backups or restore files.

## License

MIT. Copyright (c) 2026 AloneXY. See [LICENSE](LICENSE).
