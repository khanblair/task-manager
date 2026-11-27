# Progress tracker

## How to update

At the end of every session that changes code or docs, in order:

1. Update the status of each task touched.
2. Add a session log entry: what was done, what is next.
3. Add decisions to the decisions log, with the reason. Backfill `project-overview.md`'s locked-decisions table when a locked decision changes.
4. Add new questions or blockers to open questions.
5. If a task split, add the new tasks to `build-plan.md` and here.
6. If a file moved or was deleted, update `project-structure.md` and add a file changes row.
7. If a doc changed, add a doc changes row.
8. If a log passes 10 rows, archive the oldest entries to `docs/archive/progress-tracker-archive-YYYY-MM.md`.

## Status values

`Not started`, `In progress`, `In review`, `Blocked` (reason in open questions), `Done` (the "done when" criteria pass).

## Current phase

Phase 0: project setup and docs.

## Phase status

Phase 0: In progress (docs, AGENTS.md/CLAUDE.md, CI, repo, and Pages all set up; the live URL 404s until Phase 1 ships `index.html`, which is expected).

## Tasks

| ID | Owner | Status | Note |
| --- | --- | --- | --- |
| BP-0.1 | Agent | Done | Docs written; `lint-docs.py` reports `errors: 0` |
| BP-0.2 | Agent | Done | Repo created public at github.com/khanblair/task-manager over the `github-personal` SSH remote; pushed to `main` |
| BP-0.3 | Agent | In progress | Pages enabled via API (main branch, root); live URL still returns 404 until Phase 1 ships `index.html` |
| BP-0.4 | Agent | Done | `AGENTS.md` + `CLAUDE.md` written at repo root |
| BP-0.5 | Agent | Done | CI workflow + code-smell/security script added; verified against a seeded violation and against the clean repo |
| BP-1.1 - BP-4.2 | - | Not started | See build-plan.md |

## Decisions log

| Date | Decision | Reason | Docs updated |
| --- | --- | --- | --- |
| 2026-11-27 | Site code lives at the repo root, not inside `docs/` | `docs/` is reserved for project documentation | project-overview.md, project-structure.md, architecture.md |
| 2026-11-27 | Task fields: title, done, notes, due date, priority | Blair's choice when scoping | product-scope.md, architecture.md |
| 2026-11-27 | No JSON export/import backup in v1 | Blair chose to keep v1 minimal | project-overview.md, product-scope.md |
| 2026-11-27 | Theme follows OS setting on first visit, then remembers manual choice | Blair's choice when scoping | project-overview.md, product-scope.md, architecture.md |
| 2026-11-27 | Vanilla HTML/CSS/JS, zero dependencies, `localStorage` only, GitHub Pages hosting | Keep the project as basic as possible | project-overview.md, architecture.md, library-docs.md |
| 2026-11-27 | No automated test/lint/CI tooling for v1; manual checklist instead | Project size does not justify the setup cost | architecture.md, code-standards.md, build-plan.md |
| 2026-11-27 | `AGENTS.md` at repo root is the tool-agnostic source of truth; `CLAUDE.md` is a thin pointer to it | Avoids duplicating the same rules in two always-loaded files | AGENTS.md, CLAUDE.md |
| 2026-11-27 | `AGENTS.md` extras: security quick-rules, git conventions, definition-of-done checklist, accessibility quick-checklist | Blair's choice when asked what else was a must-have | AGENTS.md |
| 2026-11-27 | Supersedes the 2026-11-27 "no automated test/lint/CI tooling" row: added a GitHub Actions CI workflow (code smells, security rules, HTML validation) | Blair asked for CI covering code smells and security | architecture.md, code-standards.md, build-plan.md |

## Open questions

| # | Question | Owner | Date | Status |
| --- | --- | --- | --- | --- |
| 1 | GitHub repo `khanblair/task-manager` not yet created | Blair | 2026-11-27 | Resolved 2026-11-27: repo created, public |
| 2 | GitHub Pages not yet enabled on that repo | Blair | 2026-11-27 | Resolved 2026-11-27: enabled, serves `main` root; URL 404s until Phase 1 adds `index.html` |
| 3 | Exact accent teal may need a small adjustment once seen rendered in-browser | Blair/Agent | 2026-11-27 | Open, low priority |

## Session log

| Date | Who | What was done | Next step |
| --- | --- | --- | --- |
| 2026-11-27 | Blair + Agent | Scoped the project (site location, task fields, backup, theme behavior) via AskUserQuestion; wrote the full `docs/` set for the task-manager static site | Run the docs lint; then BP-0.2 and BP-0.3 (repo + Pages setup); then Phase 1 static shell |
| 2026-11-27 | Blair + Agent | Added `AGENTS.md` (tool-agnostic rules, code smells, security, git, definition of done, accessibility) and a thin `CLAUDE.md` pointer at repo root | BP-0.2 and BP-0.3 (repo + Pages setup); then Phase 1 static shell |
| 2026-11-27 | Blair + Agent | Added `.github/workflows/ci.yml` + `.github/scripts/check-code-smells.py` (code smells, security rules, HTML validation); verified it against a seeded violation and the clean repo; updated architecture.md/code-standards.md/build-plan.md to match. Did BP-0.2 (git init, created public repo `khanblair/task-manager` over `github-personal` SSH, pushed) and BP-0.3 (enabled Pages via API). CI run and Pages build both succeeded; live URL 404s as expected (no `index.html` yet) | Phase 1 static shell |

## File changes log

| Date | File | Change |
| --- | --- | --- |
| 2026-11-27 | All 14 files in `docs/` | Created (initial docs bootstrap) |
| 2026-11-27 | `AGENTS.md`, `CLAUDE.md` | Created at repo root |
| 2026-11-27 | `.gitignore`, `.github/workflows/ci.yml`, `.github/scripts/check-code-smells.py` | Created |

## Doc changes log

| Date | Doc | Change |
| --- | --- | --- |
| 2026-11-27 | All 14 files in `docs/` | Initial write of the full docs set |
| 2026-11-27 | `build-plan.md` | Added BP-0.4 (AGENTS.md/CLAUDE.md task) |
| 2026-11-27 | `build-plan.md` | Added BP-0.5 (CI task); rewrote "Phase 0 quality tasks" |
| 2026-11-27 | `architecture.md` | Rewrote "Automated quality checks" to describe the CI workflow |
| 2026-11-27 | `code-standards.md` | Updated "Code smells" and "Testing and coverage" to reference CI |

## Notes for later

- Consider PWA offline support and export/import backup if real daily use shows the gap (see product-scope.md roadmap).
- Consider a simple sort control (by due date or priority) if the default order feels wrong once the list has real content.
