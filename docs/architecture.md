# Architecture

## Stack (locked)

- **Language:** HTML5, CSS3, JavaScript (ES2020+, vanilla, no framework, no bundler, no transpiler).
- **Data store:** browser `localStorage` (per-origin, per-browser; no server-side store).
- **Hosting:** GitHub Pages, serving the `main` branch root of `khanblair/task-manager` at `https://khanblair.github.io/task-manager/`.

Reasons: [project-overview.md](project-overview.md) locked decisions table.

## System diagram

```
+-------------------------------------+
|  Browser tab                        |
|  index.html + style.css + app.js    |
|                                      |
|  app.js  <---->  localStorage       |
|  (one JSON array of tasks,          |
|   one theme string)                 |
+-------------------------------------+
            ^
            | static files (HTTP GET, no API)
            |
+-------------------------------------+
|  GitHub Pages (static file host)    |
+-------------------------------------+
```

There is no server process. GitHub Pages only serves files; it runs no code of ours.

## Processes

One process: the browser tab running `app.js`. No restart policy applies; a page reload re-runs everything from scratch, reading state back from `localStorage`.

## Modules and ownership

Single small file per concern, no build step to split further for v1:

- **`app.js` - storage section:** owns reading and writing `localStorage`. Exposes `loadTasks()`, `saveTasks(tasks)`, `loadTheme()`, `saveTheme(theme)`. Nothing else touches `localStorage` directly.
- **`app.js` - state section:** owns the in-memory task list and current filter/search values. Exposes functions to add, update, toggle, and delete a task, and to compute the visible (filtered) list.
- **`app.js` - render section:** owns turning state into DOM. Reads state, never mutates it, never touches `localStorage` directly.
- **`app.js` - events section:** owns wiring DOM events to state functions, then triggers a re-render.

## Internal communication

All in one JS context, direct function calls only. No events, no queues, no HTTP between parts. Error/retry rule: only the storage section can throw (a `try/catch` around every `localStorage` call); callers show the error banner described in [ui-rules.md](ui-rules.md) and keep running in memory.

## Key flows

1. **Load app:** read tasks and theme from `localStorage` -> apply theme attribute -> render the (unfiltered) list. Failure: if reading throws (corrupt JSON), start with an empty list and show the error banner.
2. **Add task:** validate title is non-empty -> build a Task -> append -> save -> re-render. Failure: empty title shows an inline message, nothing is saved.
3. **Toggle done:** find task by id -> flip `done` -> save -> re-render.
4. **Edit task:** open edit fields for that task -> on Save, validate title same as Add -> update fields -> save -> re-render. On Cancel, discard and re-render unchanged.
5. **Delete task:** `confirm()` dialog -> on OK, remove from array -> save -> re-render. On Cancel, nothing changes.
6. **Search / filter:** read search text and chip selections -> compute the visible subset of the in-memory list -> render only that subset. Storage is never touched by this flow.
7. **Toggle theme:** flip the `data-theme` attribute on `<html>` -> save the new value -> CSS variables swap automatically (no JS re-render needed beyond the attribute).

## State machines

- **Task.done:** `active` <-> `done`, triggered only by the checkbox click. No other states.
- **Theme:** `light` <-> `dark`. Initial value on first load: saved choice if present, else `prefers-color-scheme`, else `light`.

## Data model

**Task**

| Field | Type | Rule |
| --- | --- | --- |
| `id` | string | Generated with `crypto.randomUUID()`; stable for the task's life |
| `title` | string | Required, 1-200 chars |
| `notes` | string | Optional, up to 1000 chars |
| `dueDate` | string (`YYYY-MM-DD`) or `null` | Optional |
| `priority` | `"low"` \| `"medium"` \| `"high"` | Default `"medium"` |
| `done` | boolean | Default `false` |
| `createdAt` | ISO 8601 datetime string | Set once, on creation |

Delete style: hard delete, no soft-delete flag, no undo (see product-scope.md "Delete task").

## API

No network API (no server). The module boundary in "Modules and ownership" above is the internal equivalent. Shared shape: the Task fields table above is the one definition; nothing else restates it.

## Files on disk

| Path | Contents | Writer | Backup |
| --- | --- | --- | --- |
| `localStorage["task-manager:tasks"]` | JSON array of Task | `app.js` storage section | None (see product-scope.md risks) |
| `localStorage["task-manager:theme"]` | `"light"` or `"dark"` | `app.js` storage section | None |
| `localStorage["task-manager:schema-version"]` | integer, currently `1` | `app.js` storage section | None; lets a future version migrate old data instead of discarding it |

## Security model

- **Trust boundary:** the page trusts only its own code. No user-entered text is ever inserted as HTML; it is set with `textContent`, so a task titled `<script>` renders as plain text, not code.
- **No secrets, no auth:** there are no accounts, tokens, or API keys anywhere in this project.
- **No network calls:** the app never sends task data anywhere; it stays in the visitor's own browser storage, same-origin only.

## Performance budgets

| Path | Metric | Budget | How measured |
| --- | --- | --- | --- |
| First load | Page weight | Under 150KB total (HTML+CSS+JS, no images/fonts) | Browser devtools Network tab |
| First load | First paint | Under 1s on a mid-range phone, 4G | Browser devtools Performance tab |
| Any action | Re-render after add/edit/delete | Under 50ms for up to 200 tasks | Manual timing during build-plan Phase 3 pass |

## Key decisions and trade-offs

| Decision | Options considered | Choice | Given up |
| --- | --- | --- | --- |
| Storage | `localStorage` vs `IndexedDB` vs a backend | `localStorage` | Larger datasets and structured queries (not needed at this scale) |
| File split | One `app.js` vs multiple modules | One file for v1 | Easy next step to split by module section if the file grows past ~300 lines |
| Delete confirmation | Native `confirm()` vs custom modal with undo | Native `confirm()` | A softer undo-based flow; traded for less code in v1 |

## Automated quality checks

GitHub Actions (`.github/workflows/ci.yml`) runs on every push and pull request to `main`:

- `.github/scripts/check-code-smells.py` (stdlib only, no install step): file length, function length, and nesting depth against the limits in [code-standards.md](code-standards.md); and the security rules in [AGENTS.md](../AGENTS.md) (no `innerHTML` with page text, no `eval`/`document.write`/`new Function`, no external `<script src>` or network call, no committed secret-shaped string).
- `npx html-validate index.html`, once `index.html` exists, for markup errors.

Both are heuristics, not full parsers or a security scanner; they catch the common cases, not everything. Nothing here needs installing locally, it only runs in CI. Manual testing ([build-plan.md](build-plan.md), [development.md](development.md)) still covers behavior the script cannot check.
