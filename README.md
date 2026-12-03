# Project Maintainer

**Start clean. Stay organized. Resume anywhere.**

A reusable Agent Skill for keeping AI-driven software, research, and automation projects organized, understandable, and resumable across sessions.

[简体中文](README.zh-CN.md) · [Changelog](CHANGELOG.md)

## Why Project Maintainer?

AI agents can create files and implement changes quickly. Over time, however, project knowledge can become scattered across conversations, outputs can accumulate in unrelated directories, and a new session may have to reconstruct decisions that were already made.

Project Maintainer helps keep that knowledge in the project itself. It combines lightweight, day-to-day maintenance with optional workflows for handoffs, audits, and restructuring existing projects.

- Start with a directory structure appropriate to the actual project, rather than a universal template.
- Preserve important decisions, constraints, research findings, and next steps in project files.
- Resume work from existing documentation and relevant evidence instead of depending on one conversation.
- Reuse established directories and naming conventions, including when other skills generate artifacts.
- Keep formal deliverables identifiable and easy to locate.
- Restructure older projects with explicit plans, recovery records, and filesystem checks when needed.

It is designed for people who use AI agents as day-to-day project collaborators, including solo developers and researchers. Git is not required.

## Installation

### Codex

**Install with your agent:** copy and send the following prompt to Codex:

```text
Install the project-maintainer Skill from the official repository:
https://github.com/AloneXY95/project-maintainer
Use release tag v0.1.0 and install only the inner project-maintainer/ folder,
including SKILL.md, references/, scripts/, and agents/.
Install it for my user in the environment where you run, using a Skill
location this Codex installation actually discovers (normally
~/.agents/skills/project-maintainer/). Use the built-in skill installer
if available, with the version, subdirectory, and destination set explicitly.
If already installed, compare it first and ask before replacing different files.
Verify the installed file structure and report the actual installation path
and whether Codex discovers the Skill. Tell me if a new session is needed.
Do not initialize or reorganize my projects as part of installation.
```

The agent needs network and filesystem permissions to complete installation. This prompt targets Codex; installation in other agent hosts has not been verified.

**Manual installation:**

Download and extract a release archive, or obtain a copy of this repository. Copy the **inner `project-maintainer/` directory**, including `SKILL.md`, `references/`, `scripts/`, and `agents/`, into one of these locations:

| Scope | Destination |
| --- | --- |
| All projects for your user | `~/.agents/skills/project-maintainer/` |
| One project only | `<your-project>/.agents/skills/project-maintainer/` |

On Windows, `~` refers to your user home directory (normally `%USERPROFILE%`). See [OpenAI's installation reference](https://learn.chatgpt.com/docs/build-skills) for skill-directory conventions. If your Codex configuration uses a different skill location, use the location it actually discovers.

The installed directory must contain `SKILL.md` directly, not another nested `project-maintainer/` directory.

Start a new Codex session in the target project and try:

```text
Use $project-maintainer to inspect this project and explain how you would maintain it. Read-only for now.
```

For remote execution, install or make the skill available in the environment where the agent runs. Do not assume a local installation is automatically shared with another machine.

### Requirements and compatibility

- A skill-capable Codex environment with appropriate filesystem access.
- Python 3.9+ for the included ORGANIZE plan verifier; it uses only the standard library.
- No Git repository, third-party Python package, or separate API key is required by the skill itself.
- The workflow supports Windows and macOS path considerations. Historical migration tests were reported on Windows; the two included synthetic suites were also rerun on macOS with Python 3.9.6 for this preparation. This does not validate other agent hosts or full agent-driven workflows.
- The current skill instructions and reference documents are primarily in Chinese. English prompts are provided here; behavior in English-only sessions has not been systematically evaluated.

## Quick start

**New project:** explicitly invoke the skill when starting a long-lived project.

```text
Use $project-maintainer to initialize this research project.
Keep the structure lightweight and record how future sessions should resume.
```

**Existing project:** let it establish or reuse a project-level entry point.

```text
Use $project-maintainer to set up ongoing maintenance for this existing project.
Reuse the current structure where it makes sense.
```

**Next session:** once the project has an appropriate `AGENTS.md` entry, open a new conversation in the same project and state your actual task.

```text
Continue the next experiment from the current project state.
```

The agent should recover relevant project context and established directory conventions before proceeding. Explicitly invoke `$project-maintainer` if it is not selected automatically.

For routine work, continue making ordinary requests. The intended workflow is lightweight maintenance during the task, not a full audit after every edit.

## Six workflow modes

| Mode | Purpose | Example |
| --- | --- | --- |
| INIT | Establish a minimal project structure and useful entry points | Initialize this project. |
| RESUME | Recover relevant context, decisions, status, and directory conventions | Continue the previous task. |
| MAINTAIN | Organize new files, record durable project knowledge, and track deliverables | Save this decision and finish the report. |
| ORGANIZE | Investigate and restructure disorganized project files | Reorganize these completed projects by ownership and purpose. |
| CHECKPOINT | Record a stage's evidence, state, and handoff information | Prepare a handoff for the next session. |
| AUDIT | Compare documentation, files, references, and actual evidence | Audit the project structure and deliverables, read-only. |

Modes can be combined within one task. INIT, RESUME, and MAINTAIN are designed to fit into everyday work; ORGANIZE, CHECKPOINT, and AUDIT are on-demand workflows. A normal checkpoint updates project records; an independent archive or ZIP is created only when requested.

## What a maintained project can look like

This is an illustration, not a mandatory template.

```text
research-project/
├── AGENTS.md
├── README.md
├── STATUS.md
├── docs/
│   ├── decisions.md
│   └── experiments.md
├── scripts/
├── data/
├── results/
└── deliverables/
```

`AGENTS.md` records project-specific instructions and where to start. `README.md` explains the project and its actual entry points. `STATUS.md` describes the current state and next actions. A `DELIVERABLES.md` index is optional; existing documentation can also track deliverables.

Small projects may need far fewer files. Existing equivalents and naming conventions should be reused, and empty folders or redundant records should not be created just to match an example.

### Working with other skills

A spreadsheet, PDF, or reporting skill may require a particular generation or delivery path. Project Maintainer distinguishes that path from the project's long-term home for the artifact.

For example, when a spreadsheet is generated under a temporary output directory, the agent should use the project's existing results or deliverables directory where compatible with the generating skill's requirements. It should preserve mandatory paths, repair affected references, and avoid unnecessary duplicate outputs.

## Optional project and global instructions

When adopting the skill in an existing project, ask the agent to add a short entry to its existing `AGENTS.md` without replacing unrelated instructions. For example (adapt file names to the real project):

```text
This project uses project-maintainer. At the start of a new session,
read the relevant README, current status, and task evidence before
proceeding. Reuse established directory and naming conventions.
Record durable decisions and register verified deliverables as work proceeds.
```

If you want the behavior across projects, optionally append a short instruction to your user-level Codex instructions:

```text
For existing long-lived projects, recover relevant context from project
files before working. When a project uses project-maintainer, follow
its conventions for maintaining project knowledge, files, and deliverables.
```

Neither a global configuration change nor a background service is required. The skill operates during agent tasks; automatic invocation depends on the host and model.

## Advanced: restructuring an existing project

For a project with misplaced modules, scattered deliverables, or overlapping output directories, try:

```text
Use $project-maintainer to investigate and reorganize this project.
Identify file ownership, reuse sensible existing structure, preserve original
research evidence, and report the actual before/after directory layout.
```

If you only want a proposal, explicitly request a read-only inventory and proposed target tree.

The ORGANIZE workflow follows:

`DISCOVER → PLAN → EXECUTE → VERIFY → FINALIZE`

It inventories file groups across project boundaries and within projects, designs a target structure, seals a plan and baseline, performs authorized migrations, checks the resulting layout and references, and updates documentation. The bundled `organize_check.py` verifies filesystem evidence against the plan. It does **not** move files, infer semantic ownership, or restore files by itself. Recovery requires separate backups or recorded inverse operations.

For complex migrations, see [organization.md](project-maintainer/references/organization.md) and [organize-plan.md](project-maintainer/references/organize-plan.md).

## Safety, limitations, and expectations

- Keep operations within the authorized project and delivery scope. Review backups before major moves, especially when there is no reliable version history.
- Important original data, irrecoverable results, and files of unknown purpose require separate authorization before deletion. Git operations, uploads, and configuration changes are not implicitly authorized.
- The verifier checks paths, plan coverage, and file hashes within its supported topology. It cannot establish the semantic correctness of project ownership or detect every mistaken grouping. A model can also fail to follow a workflow or skip the verifier.
- Existing destination merges, symlinks, junctions, and inaccessible or external consumers require special handling; some cases require an equivalent manual verification process.
- Research experiments and paid API calls are not automatically restarted just because a project is being organized.
- Real-world legacy-project restructuring remains experimental. The maintainer's early experience is more encouraging for starting and continuously maintaining new projects than for fully reorganizing complex historical ones.

This is a workflow skill, not a filesystem security boundary, unattended file watcher, backup service, or guaranteed synchronization system.

## Repository layout

```text
.
├── README.md
├── README.zh-CN.md
├── CHANGELOG.md
├── LICENSE
├── VERSION
├── RELEASE_NOTES.md
├── .gitignore
├── docs/validation/
├── tests/
└── project-maintainer/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── scripts/organize_check.py
```

The skill uses a concise entry point, task-specific reference documents, and a standard-library Python verifier for structural migrations.

## Feedback and contributing

Issues and pull requests are welcome. Useful reports include the agent host and OS, the skill version, the exact request, the expected behavior, and a small anonymized before/after directory tree. Please remove private paths, credentials, research data, and unrelated source code.

## License

See [LICENSE](LICENSE).
