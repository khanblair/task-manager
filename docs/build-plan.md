# Build plan

## How to use this plan

Work the phases in order. Within a phase, take the lowest open task ID. A task is done only when every "done when" line is checked, with real evidence (a test run, a manual check you actually did). If work is needed that this plan does not cover, add a task here first, then build it.

## Milestones

| Milestone | Phases covered | Target date | Demo |
| --- | --- | --- | --- |
| M1: Repo ready | Phase 0 | 2026-11-28 | Live (empty) Pages URL loads |
| M2: Usable list | Phase 1-2 | 2026-11-30 | Add, toggle, edit, delete a task locally |
| M3: v1 ship | Phase 3-4 | 2026-12-04 | Live site passes the full checklist on phone and desktop |

## Phase 0: Project setup and docs

Goal: documentation and repo plumbing exist before any site code is written. No dependencies.

| ID | Task | Done when |
| --- | --- | --- |
| BP-0.1 | Write the `docs/` set | `python3 -I ~/.claude/guides/project-docs/lint-docs.py docs` reports `errors: 0` |
| BP-0.2 | `git init`, create GitHub repo `khanblair/task-manager`, push `main` | `git remote -v` shows `github-personal`; `git log` shows the initial commit on GitHub |
| BP-0.3 | Enable GitHub Pages (serve `main` branch, root folder) | `https://khanblair.github.io/task-manager/` loads without a 404 |
| BP-0.4 | Write `AGENTS.md` and `CLAUDE.md` at repo root | Both exist, `CLAUDE.md` points to `AGENTS.md`, and `AGENTS.md` covers stack, structure, commands, code smells, security, git conventions, definition of done, and accessibility |
| BP-0.5 | Add `.github/workflows/ci.yml` and `.github/scripts/check-code-smells.py` (code smells, security rules, HTML validation) | Workflow exists; running the script against a seeded violation (an over-length function, `innerHTML` use, an external script, a fake secret) reports every one and exits non-zero; running it against the clean repo passes |

### Phase 0 quality tasks

Two automated checks exist for this phase: the docs lint (fails on a broken link or a missing file) and the CI workflow from BP-0.5 (fails on a code-smell, security, or markup problem; see code-standards.md "Code smells" and architecture.md "Automated quality checks"). Neither replaces the manual testing in later phases.

## Phase 1: Static shell

Goal: the page loads, is styled, and the theme toggle works. Depends on Phase 0.

| ID | Task | Done when |
| --- | --- | --- |
| BP-1.1 | `index.html` skeleton + `style.css` tokens and reset + `app.js` boots | Page loads locally with zero console errors |
| BP-1.2 | Theme toggle wired to `data-theme` + `localStorage` + `prefers-color-scheme` default | Toggling flips colors instantly; reloading keeps the last manual choice |

## Phase 2: Core task CRUD

Goal: add, toggle, edit, delete all work and persist. Depends on Phase 1.

| ID | Task | Done when |
| --- | --- | --- |
| BP-2.1 | Add-task form (title required; notes/date/priority optional) | Submitting adds a row and clears the form; empty title shows an inline message instead |
| BP-2.2 | Toggle-done checkbox | Clicking flips strikethrough style and the change survives a reload |
| BP-2.3 | Edit task | Saved edits persist on reload; Cancel discards changes exactly |
| BP-2.4 | Delete task with `confirm()` | Confirmed delete removes the row and persists; Cancel keeps it |
| BP-2.5 | Persistence layer (`localStorage` read/write + error banner) | Tasks survive a reload; simulating a storage error shows the banner without crashing the page |

## Phase 3: Search, filter, responsive, accessibility

Goal: the list is usable at any size and findable at any length. Depends on Phase 2.

| ID | Task | Done when |
| --- | --- | --- |
| BP-3.1 | Search box (title + notes, case-insensitive) | Typing narrows the visible list live; clearing restores it |
| BP-3.2 | Status filter (all/active/done) + date filter (all/overdue/today/upcoming) | Each filter shows only matching tasks; filters combine with each other and with search |
| BP-3.3 | Responsive pass at 360/768/1024/1440px, portrait and landscape (`adapt` skill) | No horizontal scroll and every touch target is at least 44px, at all four widths, both orientations |
| BP-3.4 | Accessibility pass (labels, focus rings, contrast, keyboard-only run-through) | A full keyboard-only pass completes every action; no critical issues in a Lighthouse or axe check |

## Phase 4: Ship

Goal: v1 is live and verified for real use. Depends on Phase 3.

| ID | Task | Done when |
| --- | --- | --- |
| BP-4.1 | Visual and copy critique pass (`critique` skill) | Every row in the ui-rules.md AI-slop checklist is clean |
| BP-4.2 | Smoke test on the live Pages URL, on a real phone | Add/edit/toggle/delete/search/filter/theme all work on the deployed site, not just locally |

## Testing approach per phase

No automated test framework in v1 (see code-standards.md). Each phase's "done when" column is the test:

- **Phase 0:** the docs lint script.
- **Phase 1-3:** manual click-through of the feature just built, plus a keyboard-only pass and a check at the four widths above.
- **Phase 4:** a full smoke test on the actual deployed URL, on a real phone, not just a resized desktop browser.
