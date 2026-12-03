# Validation evidence

## Current preparation: macOS / Python 3.9.6 (2026-12-03)

Public v0.1.0 corresponds to internal v8.1. All eight Skill files are byte-identical to the supplied release draft and the previously delivered internal v8.1 archive. No Skill functionality or rule was changed. See [SHA-256 manifest](skill-sha256.json).

No project-maintainer installation was found in this Mac's usual user Skill locations. The current Windows installation was not accessible and was not independently compared in this preparation. A previous preparation report claims such a comparison; it is not treated as a current observation.

The two existing synthetic suites passed under macOS with Python 3.9.6. See the [actual captured output](current-macos.txt).

- Forward suite: 1,034 synthetic files in 10 groups; seven groups / 1,031 files relocated. Five links, an offline CLI, unchanged payload hashes and an inverse migration on a separate copy are asserted by the script. Final result: 10 groups / 3 recorded acceptance checks.
- Inventory suite: positive result of 9 groups / 1 check. Eight negative conditions are rejected as expected: uncovered final entry, byte drift, deferred inventory, dropping surveyed groups, omitted source groups, verify without a sealed plan, unbound inventory decision, and new uncovered files before begin.

Run from the repository root:

```sh
python3 -B tests/run.py
```

On Windows, use `python` if that is your Python 3 command. An existing writable temporary parent can be selected with `--work-dir .`. The wrapper copies the Skill and the two scripts into a disposable directory, then removes the generated fixtures. Run the wrapper, not the individual scripts, which write fixtures beside themselves. No model/API calls, credentials, or real project data are used.

## Installation and invocation checks

The inner Skill folder was copied to an isolated project's `.agents/skills/project-maintainer/`. Codex CLI 0.173.0-alpha.4.1 `skills/list` returned name `project-maintainer`, scope `repo`, enabled `true`, with no discovery errors. A disposable CODEX_HOME was used; existing user configuration was not changed. This checks discovery and metadata, not model behavior. User-level placement was checked against the official documentation, not separately installed.

README explicit `$project-maintainer` prompts match the Skill name and official Codex syntax. They were not executed as agent tasks. Markdown file links and heading anchors were checked against the final repository. Directory examples were checked against the actual archive; illustrative project trees remain examples.

Official reference: [Build skills](https://learn.chatgpt.com/docs/build-skills).

## Historical materials and provenance

The two test scripts and their isolation wrapper were recovered from a previously delivered Windows v0.1.0 candidate archive and copied byte-for-byte. Their upstream pre-candidate provenance cannot be independently established from the supplied draft, which contains no tests.

Selected pre-existing Chinese reports are preserved under `historical`: [v8 forward report](historical/coverage-v8-forward-REPORT.zh-CN.md), [v8 statistics](historical/coverage-v8-forward-verification.json), and [v7 report](historical/structure-v7-forward-REPORT.zh-CN.md). These report historical Windows runs; they are not fresh macOS results. Their references to plan/state/log files describe original run artifacts, which are not included. The old v7 harness is not shipped as a runnable v0.1.0 suite because it uses older fixtures/plan requirements.

Private real-project records, session transcripts, databases, original absolute-path states, credentials and unrelated research data are excluded. Current fixtures are generated synthetic data.

## Limits and license

These deterministic checks do not establish semantic ownership, guaranteed agent adherence, full agent-driven workflow correctness, universal platform support or English-only task performance. Internal rules and historical reports are primarily Chinese. Other agent hosts and Linux runtime were not tested. Historical Windows claims remain historical evidence.

The maintainer confirmed MIT and the copyright holder AloneXY on 2026-12-03. LICENSE contains the standard MIT body with Copyright (c) 2026 AloneXY. Reference: [MIT text](https://choosealicense.com/licenses/mit/).
