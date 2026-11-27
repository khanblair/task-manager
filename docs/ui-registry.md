# UI registry

## How to read an entry

Each table row: name, purpose, props (inputs it takes), states, phase (from build-plan.md), status. Status values: `planned`, `building`, `done`, `deprecated`. A component with no states listed is not done.

## Where components live

No component framework or folder structure: everything is markup in `index.html`, styled in `style.css`, and wired up in `app.js` (see project-structure.md). "Component" below means a named, reusable chunk of markup/behavior, not a separate file. Icons: one inline `<svg>` sprite defined once in `index.html`, referenced by `<use>`.

## Icons

| Name | Purpose | States | Phase | Status |
| --- | --- | --- | --- | --- |
| check | Done indicator | static | 1 | planned |
| pencil | Edit action | static | 2 | planned |
| trash | Delete action | static | 2 | planned |
| sun | Switch to light theme | static | 1 | planned |
| moon | Switch to dark theme | static | 1 | planned |
| search | Search input icon | static | 3 | planned |
| filter | Filter bar icon | static | 3 | planned |

## Primitives

| Name | Purpose | Props | States | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| Button | Primary/secondary/icon action | label, icon, variant | default, hover, focus, disabled | 1 | planned |
| TextInput | Single-line text entry | label, placeholder, required | default, focus, error | 2 | planned |
| Select | Priority picker | options, value | default, focus | 2 | planned |
| Checkbox | Done toggle | checked, label | unchecked, checked, focus | 2 | planned |

## Layout

| Name | Purpose | Props | States | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| AppHeader | Title + theme toggle, sticky | none | default | 1 | planned |
| AppShell | Centered max-width column | none | default | 1 | planned |

## Data display

| Name | Purpose | Props | States | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| TaskRow | One task's display and actions | task, onToggle, onEdit, onDelete | default, editing, done, overdue | 2 | planned |
| TaskList | The list of visible tasks | tasks, emptyMessage | populated, empty | 2 | planned |
| Badge | Due-date or priority label | label, tone | default, overdue, high-priority | 2 | planned |

## Forms

| Name | Purpose | Props | States | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| AddTaskForm | Create a task | onAdd | collapsed, expanded, invalid | 2 | planned |
| EditTaskForm | Change an existing task | task, onSave, onCancel | default, invalid | 2 | planned |

## Feedback

| Name | Purpose | Props | States | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| EmptyState | "No tasks" message | message | default | 2 | planned |
| ErrorBanner | Storage-failure message | message, dismissible | default | 2 | planned |

## Feature areas

| Name | Purpose | Props | States | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| FilterBar | Status chips, date chips, search input | value, onChange | default, active-filter | 3 | planned |

## Rules for changing entries

- Check this registry before creating a component; reuse or extend an existing one.
- Add or remove a row in the same change as the component it describes.
- A renamed or changed prop is a breaking change: update every place it is used, and log it in `progress-tracker.md`.
- Mark a row `deprecated` for one phase before removing it, and name its replacement.
