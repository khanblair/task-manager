# Product scope

## Problem

Blair wants a plain, fast place to track daily tasks without signing up for an app, installing anything, or trusting a company with the data. Sticky notes and other apps' to-do lists get scattered across tools. There is no cost figure here beyond friction: opening a heavy app for a 3-item list is overkill.

## Solution

A single web page that lists tasks, lets you add/edit/finish/delete them, search and filter them, and remembers your theme choice. No login, no server, no setup. Open the link, it works.

## Who it is for

- **Blair (primary):** wants to jot a task in under 5 seconds, see it on phone or desktop, and not think about syncing.

No secondary persona for v1 (single-user, no accounts).

## Principles and core concepts

See [project-overview.md](project-overview.md) (same names used here and in code/UI).

## Features

### Add task

- **What:** type a title and press Add (or Enter); task appears at the top or bottom of the list immediately.
- **How it works:** form validates the title is non-empty, builds a Task object, appends it to the in-memory list, saves the whole list to `localStorage`, re-renders. See flow 2 in [architecture.md](architecture.md).
- **Why:** core action; serves G1.
- **Quality checks:** empty title is rejected with an inline message, not a silent no-op; title/notes text is rendered with `textContent`, never `innerHTML` (no script injection via a task title).
- **Phase/status:** Phase 2, not started.

### Mark task done / not done

- **What:** clicking a checkbox toggles a task between done and active; done tasks show a strikethrough and muted color.
- **How it works:** flip the `done` boolean on that task, save, re-render. Flow 3 in architecture.md.
- **Why:** core action; serves G1.
- **Quality checks:** state survives reload; no confirmation needed (easily reversible).
- **Phase/status:** Phase 2, not started.

### Edit task

- **What:** an edit control opens the task's fields (title, notes, due date, priority) for change, with Save/Cancel.
- **How it works:** flow 4 in architecture.md.
- **Why:** mistakes and changing plans are normal; serves G1.
- **Quality checks:** Cancel discards changes exactly; Save re-validates the title the same way Add does.
- **Phase/status:** Phase 2, not started.

### Delete task

- **What:** a delete control asks "Delete '<title>'? This can't be undone." before removing the task.
- **How it works:** flow 5 in architecture.md; browser `confirm()` dialog, no custom modal, no undo, by design (see Out of scope).
- **Why:** destructive actions must confirm first (P5); serves G1.
- **Quality checks:** Cancel in the dialog leaves the task untouched; the task is gone from `localStorage` after confirm, not just the screen.
- **Phase/status:** Phase 2, not started.

### Search tasks

- **What:** typing in a search box narrows the visible list to tasks whose title or notes contain the text (case-insensitive).
- **How it works:** flow 6 in architecture.md; filters the in-memory list for display only, storage is untouched.
- **Why:** finding one task in a long list; serves G2 (usability).
- **Quality checks:** clearing the box restores the full list; search combines with the filters below.
- **Phase/status:** Phase 3, not started.

### Filter by status and due date

- **What:** chips for status (All/Active/Done) and due date (All/Today/Overdue/Upcoming); pick one of each, they combine with each other and with search.
- **How it works:** flow 6 in architecture.md.
- **Why:** seeing just what matters right now; serves G2.
- **Quality checks:** "Overdue" always means due date in the past and not done; combining filters never hides a task that still matches all active filters.
- **Phase/status:** Phase 3, not started.

### Switch theme

- **What:** a header button flips the whole site between light and dark colors.
- **How it works:** flow 7 in architecture.md; `data-theme` attribute on `<html>`, CSS variables per theme, choice saved to `localStorage`; on first visit (no saved choice) it follows the OS `prefers-color-scheme`.
- **Why:** comfortable reading at any time of day; serves G3.
- **Quality checks:** both themes pass the contrast rules in [ui-tokens.md](ui-tokens.md); choice persists across reload.
- **Phase/status:** Phase 1, not started.

## Integrations

None. No external system, no API calls, no analytics, no third-party script. Everything runs from the files GitHub Pages serves.

## Out of scope

See the table in [project-overview.md](project-overview.md). Revisit after v1 ships and gets real daily use, if a gap is actually felt (for example, losing data when clearing browser storage might bring export/import back).

## Roadmap beyond v1

- JSON export/import for backup and moving between browsers.
- Installable app (PWA) with offline page load.
- Optional manual sort or drag-to-reorder.
- Due-date reminders (would need notification permission).

None of these are committed; each needs its own scoping pass first.

## Risks

| Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- |
| User clears browser data and loses all tasks | Medium | Medium | Documented clearly in mobile.md and development.md; export/import is the roadmap fix | Blair |
| `localStorage` unavailable (private browsing, quota full) | Low | Medium | Catch the error, show a banner, keep working in memory for the session | Blair |
| Low contrast or color-only priority/overdue cues | Low | Medium | Contrast rules and "never color alone" principle (P4), checked in ui-rules.md | Blair |

## Benchmarks

Reference: a plain checklist app (for example a phone's built-in Reminders list view). Target: add a task and check one off in under 5 seconds each, with no tutorial needed.

## Glossary

| Term | Meaning |
| --- | --- |
| Task | One to-do item: title, optional notes, optional due date, priority, done state |
| Priority | Low, medium, or high importance on a task |
| Due date | The date a task should be finished by |
| Overdue | A task whose due date has passed and is not done |
| Active | A task that is not done |
| Done | A task marked finished |
| Theme | The light or dark color mode of the site |
| Filter | Narrows which tasks are shown, without changing stored data |
| Search | Text match against title and notes, narrows the shown list |
