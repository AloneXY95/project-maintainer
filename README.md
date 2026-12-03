# Project Maintainer

**Start clean. Stay organized. Resume anywhere.**

A reusable Agent Skill for keeping AI-driven software, research, and automation projects organized, understandable, and resumable across sessions.

[简体中文](README.zh-CN.md) · [Changelog](CHANGELOG.md)

## Why Project Maintainer?

AI can quickly create code, experiment results, and deliverables. As a project progresses, however, important decisions can become scattered across conversations, and files can accumulate in unrelated directories. When a new session takes over, users often have to explain everything again.

Project Maintainer aims to keep essential knowledge in the project itself and maintain its file structure throughout everyday work.

- Create directories based on actual needs, without imposing a universal template.
- Record important decisions, constraints, research findings, and next steps promptly, even when no code changes.
- Recover context from project documents and actual evidence in new sessions, preserving existing classifications and naming conventions.
- Give formal deliverables clear locations and coordinate generation and delivery paths with other skills.
- Reorganize legacy projects when needed, including migration planning and verification.

It is designed for individual developers and researchers who regularly use AI agents to advance long-term projects. Git is not required.

## Installation

**Quick install**

```bash
npx skills add AloneXY95/project-maintainer --skill project-maintainer -g
```

Run this in your terminal, or ask your agent to run it.

## Real-world usage

Project Maintainer grew out of everyday AI-assisted research and development. As projects expanded across multiple conversations, scripts, experiment results, reports, temporary files, and historical records gradually accumulated, making projects harder to navigate and resume.

The following examples are simplified from two real research projects: a legacy project developed before adopting Project Maintainer, and a newer project maintained with the skill from the beginning.

### Without Project Maintainer

```text
research-project/
├── configs/
├── core/
├── data/
├── experiments/
├── outputs/
├── prompts/
├── research/
├── scripts/
├── tests/
├── troubleshooting/
├── final-results/
├── experiment-delivery/
├── archived-materials/
├── 01_check_environment.cmd
├── 02_preview_run.cmd
├── 03_analyze_only.cmd
├── AGENTS.md
├── README.md
├── HANDOFF.md
├── TASK_PROGRESS.md
├── current_target.txt
├── pending_results.txt
├── cleanup_notes.md
├── runtime_settings.json
├── results_index.md
└── ...
```

As the project evolved, files accumulated around different tasks and sessions. Related materials became scattered across directories, documentation grew, and locating the current deliverables required increasingly detailed knowledge of the project's history.

### With Project Maintainer

```text
research-project/
├── AGENTS.md
├── README.md
├── ROADMAP.md
├── DELIVERABLES.md
├── materials/
└── collection/
    └── official-sources/
        ├── results/
        ├── verification/
        ├── scripts/
        ├── logs/
        ├── evidence/
        ├── archive/
        └── README.md
```

The newer project keeps its root focused on essential project context and major work areas. Each research task has its own organized workspace, with clear locations for results, scripts, verification records, evidence, logs, and historical artifacts.

This makes it easier to:

- Navigate the project without reading every file.
- Locate formal deliverables and distinguish them from intermediate artifacts.
- Preserve research decisions, evidence, and progress across conversations.
- Resume work in a new agent session using existing project conventions.
- Maintain a consistent structure as new tasks and results are added.

These examples illustrate the project's intended everyday maintenance workflow. Directory structures remain adaptive to the needs of each project.

**The goal is not to repeatedly clean up a messy project. It is to keep the project organized as it grows.**
### Requirements

- A skill-capable agent environment with appropriate filesystem permissions.
- Python 3.9+ for the included ORGANIZE verifier; it uses only the standard library.
- The skill itself does not require Git, third-party Python packages, or an additional API key.

## Quick start

**New project**

```text
Use $project-maintainer to initialize this research project.
Keep the structure lightweight and establish an entry point for future sessions.
```

**Existing project**

```text
Use $project-maintainer to set up ongoing maintenance for this project.
Reuse the existing directory structure wherever it makes sense.
```

**Continue in a new conversation**

If the project already has a suitable continuity entry in `AGENTS.md`, start a new conversation in the same project and state your task directly:

```text
Continue the next experiment based on the project's current state.
```

The agent should first recover the context and directory conventions relevant to the current task. If the skill is not invoked automatically, explicitly specify `$project-maintainer`.

For everyday work, make ordinary development, research, or documentation requests. There is no need to issue a full organization instruction each time.

## Six workflow modes

| Mode | Purpose | Example |
| --- | --- | --- |
| INIT | Initialize project structure and documentation entry points | Initialize this project. |
| RESUME | Recover context, decisions, progress, and directory conventions | Continue the previous task. |
| MAINTAIN | Organize everyday files, record project knowledge, and manage deliverables | Save this decision and finish the report. |
| ORGANIZE | Investigate and reorganize the actual file structure | Organize these two legacy projects by ownership. |
| CHECKPOINT | Record a stage's evidence, state, and handoff information | Prepare a handoff for the next session. |
| AUDIT | Check actual files, documentation, references, and deliverables | Inspect the directories and deliverables, read-only. |

INIT, RESUME, and MAINTAIN fit into everyday project work. The other modes are invoked as needed, and multiple modes can be combined within one task. A normal checkpoint updates project records; a separate ZIP or snapshot is created on request.

## Example directory structure

This is an illustration, not a fixed template.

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

`AGENTS.md` defines project conventions and where new sessions should begin. `README.md` provides the project overview and actual execution entry points. `STATUS.md` records the current state and next steps. When multiple deliverables or versions need tracking, use `DELIVERABLES.md` or an existing deliverables index.

Simple projects do not need this many files. Reuse existing files that serve the same purpose, and avoid creating empty directories or duplicate documentation merely for consistency.

### Working with other skills

Spreadsheet, PDF, reporting, and other skills may have their own generation paths. Project Maintainer distinguishes build staging locations, long-term project storage, and user delivery locations.

For example, after a spreadsheet skill generates a finished artifact in a temporary output directory, the agent should follow the project's established deliverable organization while respecting that skill's mandatory requirements, repair affected references, and avoid unnecessary parallel directories and duplicate copies.

## Optional project and global instructions

Ask the agent to append a short entry like the following to the project's existing `AGENTS.md`, adapting file names to the actual project and preserving existing conventions:

```text
This project uses project-maintainer. At the start of a new session,
read the project README, current status, and task-related evidence,
then proceed directly with the request. Reuse existing directory roles
and naming conventions. Promptly record decisions with lasting value,
and register and verify formal deliverables.
```

To guide everyday maintenance across multiple long-term projects, you can also append the following to your global Codex instructions:

```text
When taking over an existing long-term project, first recover the
necessary context from project files. For projects using
project-maintainer, follow the skill to maintain project knowledge,
files, and deliverables.
```

Global configuration is optional. The skill does not run continuously in the background, and automatic invocation depends on the host and model.

## Advanced: reorganizing legacy projects

```text
Use $project-maintainer to organize this existing project.
Determine where files belong, reuse sensible structure, preserve research
evidence, and show the actual before-and-after directory layouts.
```

If you only want a proposal, explicitly request a read-only inventory and target directory design.

ORGANIZE follows `DISCOVER → PLAN → EXECUTE → VERIFY → FINALIZE`, covering inventory across and within projects, target tree design, plan sealing, actual file migration, reference repair, and acceptance checks.

The included `organize_check.py` checks actual paths, inventory coverage, and file integrity against the plan. It does not move files, infer semantic ownership, or automatically roll back changes; recovery requires actual backups or recorded inverse operations.

For detailed rules, see [File organization](project-maintainer/references/organization.md) and [Migration plans and verification](project-maintainer/references/organize-plan.md).

## Feedback and contributing

Feedback through issues and pull requests is welcome. Include the skill version, platform, exact request, expected behavior, and anonymized before-and-after directory trees. Do not submit private paths, credentials, unpublished research data, or unrelated project source code.

## License

See [LICENSE](LICENSE).
