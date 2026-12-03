# Changelog

## 0.1.0 — initial public release

Based on the maintainer's internal v8.1 iteration. The public version number starts at 0.1.0; the internal version is retained here for traceability.

### Features

- Six composable modes: INIT, RESUME, MAINTAIN, ORGANIZE, CHECKPOINT, and AUDIT.
- Adaptive project structure, project-local context recovery, durable decision records, and deliverable tracking.
- Research-oriented recordkeeping for inputs, evidence, environments, and useful failed experiments.
- Legacy-project organization with multi-level inventory, sealed migration plans, filesystem verification, and recovery guidance for projects without Git.
- Lightweight daily maintenance and support for existing documentation conventions.

### Changes in internal v8.1

- Recover existing directory roles, naming conventions, and deliverable locations when resuming a project.
- Reuse existing directories for new outputs where appropriate.
- Distinguish other skills' generation paths from long-term project storage and user delivery paths, respecting mandatory output requirements.

### Validation and known limitations

- The maintainer reports Windows-based synthetic migration tests and initial real-project usage. Two existing synthetic suites and selected historical reports are now included; the suites were rerun on macOS / Python 3.9.6. See [validation evidence](docs/validation/README.md). No independent cross-platform certification is claimed.
- Complex legacy reorganizations may be incomplete. Semantic ownership, exceptions, and reference correctness still require agent judgment.
- Automatic invocation and workflow adherence are not guaranteed.
- The included verifier checks the plan and filesystem state; it is not a migration executor, rollback engine, or backup utility.
