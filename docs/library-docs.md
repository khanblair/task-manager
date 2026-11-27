# Library docs

## Rules for adding a library

Check this file first. A new library needs: a clear need plain CSS/JS cannot reasonably meet, an actively maintained project, a license compatible with this repo, a small size, and no overlap with something already approved. Add its entry here in the same change as adding it. This project's locked decision is zero dependencies (see project-overview.md), so adding any library also needs the user's explicit approval first, not just this checklist.

## Libraries by area

None. This project has no `package.json`, no `node_modules`, and no `<script src>` pointing at a third-party library. `index.html`, `style.css`, and `app.js` are plain, dependency-free HTML/CSS/JS.

## Usage notes and gotchas

Not applicable (no libraries in use).

## Open library decisions

None currently open.

## Banned libraries

Nothing is formally banned, but anything in these categories needs explicit user approval before it is added, since it would break the zero-dependency decision:

| Category | Example | Use instead |
| --- | --- | --- |
| UI framework | React, Vue | Plain HTML/CSS/JS, as already decided |
| CSS framework | Bootstrap, Tailwind | Hand-written CSS using the tokens in ui-tokens.md |
| Date library | moment, dayjs | Native `Date` and `Intl.DateTimeFormat` |
