# UI rules

## Core rules

- One primary action per view: "Add task" is the only primary-styled button.
- Mobile-first and responsive; checked at 360, 768, 1024, 1440px, no sideways scroll at any of them.
- Tokens ([ui-tokens.md](ui-tokens.md)) and registry components ([ui-registry.md](ui-registry.md)) first; no one-off styles.
- States shown where they apply: empty, error, and success (see "Feedback states" below; no loading state is needed, `localStorage` reads are synchronous).
- Every control reachable and usable by keyboard and by touch.
- Simple English; quiet surfaces (soft borders, at most two shadow levels); no emoji, no em-dashes.

## UX benchmark

Judged against a plain checklist app, for example a phone's built-in Reminders list view, not a kanban or project-management tool. Target: add a task and check one off in under 5 seconds, with no tutorial needed.

## Layout

Single column, max-width 720px, centered on `md` and above, full width below it. A sticky header holds the app title and the theme toggle. Below it: the add-task form, then the search/filter bar, then the task list. No sidebar, no extra columns at any width; this is one list, not a dashboard.

## Rules per view

There is one view (single-page app, no routing): **Task list**.

- **Purpose:** see and manage all tasks.
- **Primary action:** Add task.
- **Content order:** header -> add-task form -> search/filter bar -> task list.
- **Empty:** no tasks at all -> "No tasks yet. Add your first one above." No tasks match the current search/filter -> "No tasks match your search or filters."
- **Loading:** none; reads are synchronous.
- **Error:** a dismissible banner at the top if `localStorage` read/write fails (see architecture.md "Security model" and "Key flows").

## Key element anatomy

- **Task row:** checkbox (done toggle) + title (strikethrough and muted when done) + due-date badge (shows "Overdue" in `--color-danger` if past and not done) + priority label + edit icon button + delete icon button. Notes line shows only if the task has notes. Due-date badge shows only if a due date is set.
- **Add-task form:** title input (required, placeholder "Add a task...") + Add button. A "more details" disclosure reveals notes, due date, and priority, collapsed by default so the primary flow stays to one field.
- **Filter bar:** status chips (All/Active/Done), date chips (All/Today/Overdue/Upcoming), and a search input with a search icon.
- **Theme toggle:** one icon button in the header; sun icon shown in dark mode (press for light), moon icon shown in light mode (press for dark); `aria-pressed` and `aria-label` reflect the current state.

## Interactions

- **Delete:** native `confirm()` dialog, "Delete '<title>'? This can't be undone." No separate undo; a deliberate v1 choice (see architecture.md "Key decisions").
- **Edit:** the row switches to an inline editable state with Save and Cancel. Cancel discards changes exactly.
- **Toggle done:** no confirmation; easily reversible.
- **Search:** filters live on every keystroke, no submit button needed.

## Feedback states

- **Loading:** none needed.
- **Empty:** centered muted message, see "Rules per view" above.
- **Error:** top banner, dismissible, `--color-danger` background tint, states cause and effect in one sentence.
- **Success:** no toast; the visible change (row appears, updates, or disappears instantly) is the feedback.

## Writing rules

- Verb-first buttons: "Add task", "Save", "Cancel", "Delete".
- Sentence case everywhere, not Title Case.
- Errors state the cause and the fix: "Could not save. Your browser storage may be full or private browsing is on. Your tasks are still visible but will not be saved after you close this tab."
- Common words only. Glossary terms (Task, Priority, Due date, Overdue, Active, Done) are used the same way in copy, code, and docs.

## Accessibility

- Contrast per [ui-tokens.md](ui-tokens.md).
- Every input has a visible `<label>`.
- Landmarks: `<header>`, `<main>`. Heading order: `<h1>` app title, then section headings if any are added.
- Keyboard: the full flow (add, toggle, edit, delete, search, filter, theme) is reachable with Tab; Enter/Space activates buttons and checkboxes; Escape cancels an open edit.
- Screen reader: the task list is a real `<ul>`/`<li>`; each checkbox's accessible name is the task title; an `aria-live="polite"` region announces "Task added" and "Task deleted."

## Performance and responsive layouts

Budgets: see [architecture.md](architecture.md) "Performance budgets." Layout changes per breakpoint: the add-task form's optional fields stay collapsed below 640px; filter chips wrap to a second row below 400px if needed; a task row's title and metadata stack vertically below 360px if needed, so nothing ever scrolls sideways.

## Do and don't

- Do: label the Add button with visible text. Don't: an icon-only plus button with no text or `aria-label`.
- Do: keep a "Done" filter so finished tasks are still reachable. Don't: hide completed tasks with no way back to them.
- Do: pair the overdue badge with the word "Overdue". Don't: show it as a red dot with no label.

## AI slop checklist (visuals and copy)

| Tell | This product's rule |
| --- | --- |
| Gradient hero | None; there is no hero, only a plain header |
| Uniform card grid with icon circles | Not used; this is a list, not a card grid |
| Emoji icons | The hand-drawn SVG set (ui-tokens.md) only |
| Stock illustrations | None |
| Placeholder copy ("Lorem ipsum") | Real copy only, written per "Writing rules" above |
| Shadow on every card | Only the add-task form and edit panel get `--shadow-sm`; rows stay flat |
| Dark or thick borders | One 1px soft border token only |
| Em-dashes | None in UI copy |
| Jargon | Plain words only; glossary terms, not "entity" or "record" |
| Breakage at 360px | Checked in build-plan.md BP-3.3 |

## Process note for agents

Run the `ui-craft` skill before building any UI, `adapt` for the responsive pass, and `critique` before calling a view done (see build-plan.md BP-3.3 and BP-4.1).
