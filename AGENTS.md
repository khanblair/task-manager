# AGENTS.md — task-manager

A static to-do list site: plain HTML, CSS, and JavaScript, no backend, no build step, no dependencies. Hosted on GitHub Pages. Full detail lives in [docs/](docs/README.md); read `docs/README.md` first for anything non-trivial.

## Stack

- HTML5 + CSS3 + vanilla JS (ES2020+), `<script type="module">`. No framework, no bundler.
- Data: browser `localStorage` only. No server, no API, no network calls.
- Hosting: GitHub Pages, `main` branch, root folder.

## Structure

- `index.html`, `style.css`, `app.js` at repo root — the whole site.
- `docs/` — project documentation only, never shipped to the live site.
- Full tree and naming rules: [docs/project-structure.md](docs/project-structure.md).

## Commands

Local preview: `python3 -m http.server 8000`, then open `http://localhost:8000`. Do not open `index.html` via `file://` — module scripts need a real server. No lint, build, or test script exists (see [docs/development.md](docs/development.md)).

## Code smells

| Limit | Value |
| --- | --- |
| Function length | Under 40 lines |
| File length | Under 300 lines (split `app.js` by concern past this) |
| Nesting depth | At most 3 levels |

No automated linter is configured; review these by eye on every change. Full list (including AI-slop tells): [docs/code-standards.md](docs/code-standards.md).

## Security

- Never render task text (title, notes) with `innerHTML` — use `textContent`. A task's own text must never run as code.
- Never commit secrets, API keys, or tokens. This project needs none.
- Never add a network call, analytics script, or third-party `<script src>` without the user's explicit approval — the locked design is zero external requests.

## Git conventions

- Branches: `feat/<short-name>`, one build-plan task per branch.
- Commits: `type: summary` (e.g. `feat: add task search`, `fix: overdue off by one day`).
- Push to the `khanblair` GitHub account over the `github-personal` SSH remote.

## Definition of done

Before calling any code change finished:

1. `python3 -I ~/.claude/guides/project-docs/lint-docs.py docs` still reports `errors: 0` (if docs changed).
2. Manual click-through of the feature just built, with zero console errors.
3. Checked at 360, 768, 1024, and 1440px, portrait and landscape — no sideways scroll.

Full phase-by-phase criteria: [docs/build-plan.md](docs/build-plan.md).

## Accessibility

- Every control reachable and usable by keyboard alone.
- Every input has a visible `<label>`.
- Touch targets at least 44x44px.
- Never carry meaning by color alone — pair it with text or an icon (priority, overdue, done).

Full rules: [docs/ui-rules.md](docs/ui-rules.md).

## New dependency?

Don't, without asking first. v1's locked decision is zero dependencies. See [docs/library-docs.md](docs/library-docs.md).
