# Code standards

## Repo layout

See [project-structure.md](project-structure.md).

## General rules

- Write the simplest code that passes the manual checklist in [build-plan.md](build-plan.md).
- Names match the glossary in [product-scope.md](product-scope.md): `Task`, `done`, `priority`, `dueDate`, not synonyms for the same thing.
- Handle errors only at the boundary that can act on them: the `localStorage` read/write calls in `app.js` are the one place that catches errors (see architecture.md "Internal communication").

## Per-language rules

**HTML**

- Semantic elements (`header`, `main`, `ul`/`li` for the task list), one `<h1>` per page.
- Every input has a visible, associated `<label>`.

**CSS**

- Tokens only (see [ui-tokens.md](ui-tokens.md)); no hard-coded colors, spacing, or font sizes in `index.html` or `app.js`.
- Mobile-first: write the base (no media query) styles for phones, add `min-width` queries for larger screens.

**JavaScript**

- Vanilla ES2020+, no framework, no bundler, loaded with `<script type="module">`.
- Small, named functions; no global mutable state beyond a single `state` object (current tasks, current filter/search values).
- Never use `innerHTML` with task data (title or notes); use `textContent` or `setAttribute` to avoid script injection via a task's own text (see architecture.md "Security model").

## Styling

Tokens only, no hard-coded values. See [ui-tokens.md](ui-tokens.md).

## Testing and coverage

No automated test suite for v1: a static site with no backend, at this size, does not carry its own test runner (CI checks code smells, security, and markup, not behavior). The gate for behavior is the manual checklist in [build-plan.md](build-plan.md) and [development.md](development.md). A bug fix adds a manual repro step to that checklist so the same bug cannot silently come back.

## Security

See [architecture.md](architecture.md) "Security model." The one rule that matters here: never render a task's title or notes with `innerHTML`.

## Performance

See [architecture.md](architecture.md) "Performance budgets."

## Git workflow

- Branches: `feat/<short-name>` for each task from build-plan.md, merged into `main`.
- Commits: `type: summary` (for example `feat: add task search`, `fix: overdue check off by one day`).
- Pull requests: one build-plan task per PR, small enough to read in one pass. Push to `github-personal` (SSH), under the `khanblair` account.

## Code smells

Watch list, enforced automatically by `.github/workflows/ci.yml` (see [architecture.md](architecture.md) "Automated quality checks"); still worth a glance by eye, since the check is a heuristic, not a full parser:

| Limit | Value |
| --- | --- |
| Function length | Under 40 lines |
| File length | Under 300 lines (split `app.js` by concern if it grows past this) |
| Nesting depth | At most 3 levels |

Review checklist: does this change add a dependency without an entry in library-docs.md? Does it use `innerHTML` with task data? Does it skip the confirm step on delete?

## AI slop in code, tests, and writing

| Tell | Do instead | Caught by |
| --- | --- | --- |
| A comment restating what the code already says | Delete it, or explain only a non-obvious why | Manual review |
| A new helper function used exactly once, for no clarity gain | Inline it | Manual review |
| Defensive `try/catch` around code that cannot throw | Remove it; only the storage calls can throw | Manual review |
| Vague commit messages ("update stuff") | `type: summary` format above | Manual review |

Word list for writing: see the "Writing style" table in [project-overview.md](project-overview.md).

## Writing and copy

See [project-overview.md](project-overview.md) "Writing style rules."

## Rules for AI agents

- Read `docs/README.md`, then this file, before the first edit.
- Ask with `AskUserQuestion` when a requirement is unclear and no sensible default exists, and before any wide-blast-radius action. Simple English with detail: what each option means and what changes with each; recommended option first. For small, reversible work, pick the default and skip writing a plan document.
- Change only what the task requires; report unrelated issues instead of fixing them in the same change.
- Run through the manual checklist for the task before claiming it is done; quote the real result on failure.
- No new dependency without a `library-docs.md` entry (and the user's approval, since v1's locked decision is zero dependencies).
- Update `project-structure.md` and `progress-tracker.md` in the same change that adds, moves, or deletes a file.
