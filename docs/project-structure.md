# Project structure

## Rules for keeping this true

- Update this file in the same change that adds, moves, or deletes a file.
- Every listed file has a one-line purpose.
- A file that does not exist yet is marked `(planned)`.
- If this tree and the disk disagree, the disk wins; fix this file.

## File tree

```
task-manager/                   repo root; GitHub Pages serves this folder directly from `main`
├── index.html                  (planned) single page: header, add-task form, filter/search bar, task list
├── style.css                   (planned) all styles: tokens, layout, components, both themes
├── app.js                      (planned) all behavior: storage, state, render, events (loaded as a module)
├── .nojekyll                   (planned) tells GitHub Pages to skip Jekyll processing
├── README.md                   (planned) repo-root readme: what this is, link to the live site, link to docs/README.md
└── docs/                       project documentation; never shipped to the live site
    ├── README.md                doc map and reading order
    ├── project-overview.md      what it is, goals, scope, locked decisions
    ├── product-scope.md         features in detail, risks, glossary
    ├── architecture.md          how it is built, data model, flows
    ├── project-structure.md     this file
    ├── build-plan.md            phases, tasks, done-when criteria
    ├── code-standards.md        how code is written here
    ├── development.md           how to run and test it
    ├── library-docs.md          allowed libraries (none, for now)
    ├── ui-tokens.md             exact design values (colors, type, spacing)
    ├── ui-rules.md              how the UI looks and behaves
    ├── ui-registry.md           planned UI components
    ├── mobile.md                phone-browser behavior
    └── progress-tracker.md      live status, decisions log, session log
```

## Generated files

None. No build step produces any file in this project; everything committed is hand-written.

## Where tests go

No automated test suite in v1 (see [code-standards.md](code-standards.md)). The manual test checklist lives in [build-plan.md](build-plan.md)'s "Testing approach per phase" and in [development.md](development.md)'s "Testing notes."

## Naming rules

- Files: lower-kebab-case (`index.html`, `style.css`, `app.js`).
- CSS custom properties (tokens): `--color-*`, `--space-*`, `--font-*`, `--radius-*`, `--shadow-*`, `--duration-*`, `--z-*`. Example: `--color-accent`.
- JavaScript: camelCase for variables and functions (`loadTasks`, `dueDate`). No classes planned; plain functions and one `state` object are enough at this size.
- `localStorage` keys: prefixed `task-manager:` (example: `task-manager:tasks`).

## Shared and special files

- `index.html` is the one entry point; it loads `style.css` and `app.js`.
- `app.js` is the only file that reads or writes `localStorage` (see architecture.md "Modules and ownership").
- No environment config file exists or is needed (fully static, no environment variables).
