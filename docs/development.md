# Development

## Required tools

| Tool | Minimum version | Check it |
| --- | --- | --- |
| A modern browser | Latest Chrome, Firefox, or Safari | Open it, check Help > About |
| Python 3 (for a local static server) | 3.8+ | `python3 --version` |
| Git | Any recent version | `git --version` |
| GitHub CLI (optional) | Any recent version | `gh --version` |

No Node.js, no package manager, no dependencies to install: this project has no `package.json`.

## First-time setup

```bash
git clone git@github-personal:khanblair/task-manager.git
cd task-manager
```

No install step. There is nothing to download; `index.html`, `style.css`, and `app.js` are the whole site.

## Workspace layout

Single folder, no monorepo. See [project-structure.md](project-structure.md).

## Dev mode

```bash
python3 -m http.server 8000
```

Open `http://localhost:8000` in a browser. You should see the task list page load with no console errors.

Do not open `index.html` directly with `file://`: `app.js` loads as an ES module, and browsers block module loads from `file://` with a CORS-like error. Always use the local server above.

## Environment variables

None. The site is fully static; nothing reads `process.env` or any config file.

## Real services in dev

None. The only "service" is the browser's own `localStorage`, which needs no setup or start command.

## Everyday commands

The local server command above is the only command this project has. There is no lint, build, or test script (see [code-standards.md](code-standards.md) "Testing and coverage").

## Testing notes

Manual checklist: see [build-plan.md](build-plan.md) "Testing approach per phase."

Reset test data: open browser devtools > Application tab > Local Storage > remove the `task-manager:*` keys, or run `localStorage.clear()` in the console while on the page.

## Production builds

None. The files committed to `main` are the exact files GitHub Pages serves; there is no build, minify, or transpile step for v1.

## Signing

Not applicable. This is a static website, not a signed app or package.

## Versions and release steps

Versioning is optional at this size; an optional git tag like `v0.1.0` can mark the first ship.

Release steps:

1. `git push github-personal main`.
2. Wait about a minute for GitHub Pages to rebuild.
3. Open `https://khanblair.github.io/task-manager/` and run the Phase 4 smoke test from build-plan.md.
4. If something is broken, `git revert` the bad commit and push again (rollback).

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Theme toggle does not persist | `localStorage` blocked (private/incognito mode) | Expected; tell the user data will not persist in private browsing |
| Module script fails with a CORS-like error | Page opened via `file://` | Use the local server (`python3 -m http.server`) instead |
| Pages shows a 404 | Pages not enabled, or set to the wrong branch/folder | Repo Settings > Pages: set source to `main` branch, `/ (root)` |
| Tasks vanish after a browser update or "clear data" | `localStorage` was cleared | Expected for v1 (no backup); see product-scope.md risks and roadmap |
