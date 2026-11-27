# Project overview

## What it is

Task Manager is a small to-do list website. It runs entirely in the browser (HTML, CSS, JavaScript, no server, no build step) and saves tasks in the browser's own storage. It is hosted as a free static site on GitHub Pages.

## Goals and success criteria

| # | Goal | Target date | How it is measured |
| --- | --- | --- | --- |
| G1 | v1 live on GitHub Pages | 2026-12-04 | Add, toggle done, edit, and delete all work with zero console errors in Chrome, Firefox, and Safari |
| G2 | Usable on any screen | 2026-12-04 | No sideways scroll and all touch targets at least 44px, checked at 360, 768, 1024, 1440px, portrait and landscape |
| G3 | Theme switch works | 2026-12-04 | Toggling light/dark updates instantly and the choice survives a page reload |

## Audience

- **Primary:** Blair, for personal daily task tracking in their own browser.
- **Secondary:** none. This is a single-user, no-account project. Anyone else who opens the link gets their own separate set of tasks in their own browser.

## Principles

- **P1 - No backend, ever (v1):** if a feature needs a server, it is out of scope for v1.
- **P2 - Zero dependencies first:** write plain CSS/JS before reaching for a library.
- **P3 - Mobile-first:** design and test the phone layout before the desktop layout.
- **P4 - Never color alone:** priority, overdue, and status always pair color with text or an icon.
- **P5 - Never lose a task silently:** destructive actions (delete) always confirm first.

## Core concepts

- **Task:** one to-do item: title, optional notes, optional due date, priority, done state.
- **Priority:** low, medium, or high importance on a task.
- **Overdue:** a task with a due date in the past that is not done.
- **Theme:** the light or dark color mode of the site.
- **Filter:** narrows which tasks are shown (by status or due date) without changing stored data.
- **Search:** narrows which tasks are shown by matching typed text against title and notes.

Full glossary: [product-scope.md](product-scope.md).

## Feature list (v1)

1. Add a task (title required; notes, due date, priority optional).
2. Mark a task done or not done.
3. Edit a task.
4. Delete a task (asks for confirmation first).
5. Search tasks by text.
6. Filter tasks by status (all/active/done) and by due date (all/today/overdue/upcoming).
7. Switch theme (light/dark); follows the OS setting on first visit, then remembers the user's own choice.

Detail for each: [product-scope.md](product-scope.md).

## V1 scope and out of scope

**In scope:** the 7 features above, a responsive layout for phone/tablet/desktop in both orientations, hosting on GitHub Pages.

**Out of scope for v1:**

| Item | Reason |
| --- | --- |
| Accounts, login, multi-device sync | No backend by design (P1) |
| JSON export/import backup | Blair chose to keep v1 minimal; data stays in one browser's storage |
| Recurring tasks, subtasks, reminders, notifications | Adds complexity beyond a basic list |
| Drag-and-drop reorder | A fixed sort (by due date) is enough for v1 |
| Offline/installable app (PWA) | Needs a service worker; revisit later if wanted |
| Multiple lists or projects | Keep to one flat list for v1 |

## Locked technical decisions

| Decision | Choice | Reason |
| --- | --- | --- |
| Site code location | Repo root (`index.html`, `style.css`, `app.js`) | `docs/` is reserved for documentation; keeps GitHub Pages set to "serve main, root" |
| Frontend stack | Plain HTML + CSS + JavaScript, no framework, no bundler | Smallest possible basic site, no build step |
| Data storage | Browser `localStorage` | No backend wanted; data stays per browser |
| Backup/export | None in v1 | Blair chose to keep it minimal |
| Theme default | Follow OS `prefers-color-scheme` on first visit, then remember the manual choice | Good default plus user control |
| Hosting | GitHub Pages, serve the `main` branch root | Matches "as basic as possible," no Actions or build step |
| GitHub account | Personal account `khanblair`, SSH remote `github-personal` | Blair's standing convention |

Changing any of these is a flagged event: log it in `progress-tracker.md`'s decisions log and fix every doc that assumed it.

## Map of all docs

See [README.md](README.md) for the full doc map and reading order.

## Writing style rules

- Simple English: short words, short sentences, active voice. Name the thing; give the number.
- Explain a technical term once, in the same line, or use the common word.
- No em-dashes, no emoji, no bold on every other phrase.

| AI slop tell | Write instead |
| --- | --- |
| delve, leverage, utilize, harness, elevate, streamline | use, run, open, improve |
| seamless, robust, cutting-edge, game-changer, comprehensive solution | the concrete property ("retries 3 times") |
| "It's worth noting that", "In today's fast-paced world", "Let's dive in" | start with the point |
| "Not just X, but Y", "whether you're A or B" | state the fact once |
| Exactly three adjectives or benefits | list the true ones |
| Closing recap that repeats the section | end at the last new fact |
