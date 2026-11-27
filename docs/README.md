# Task Manager docs

A small, static to-do list website (HTML/CSS/JS, no backend), hosted free on GitHub Pages.

## Doc map

| File | Answers |
| --- | --- |
| [project-overview.md](project-overview.md) | What is it, who is it for, what is in v1, what is decided? |
| [product-scope.md](product-scope.md) | What exactly does it do, feature by feature, and why? |
| [architecture.md](architecture.md) | How is the system built, and how do its parts talk? |
| [project-structure.md](project-structure.md) | Where does each file live, and what is it for? |
| [build-plan.md](build-plan.md) | What gets built, in what order, and when is it done? |
| [code-standards.md](code-standards.md) | How is code written here? |
| [development.md](development.md) | How do I run, test, and build it? |
| [library-docs.md](library-docs.md) | Which libraries are allowed, and how are they used? |
| [ui-tokens.md](ui-tokens.md) | What are the exact design values? |
| [ui-rules.md](ui-rules.md) | How should the UI look, read, and behave? |
| [ui-registry.md](ui-registry.md) | Which UI components exist, with what props and states? |
| [mobile.md](mobile.md) | How does it behave on a phone? |
| [progress-tracker.md](progress-tracker.md) | Where are we now, and what changed? |

## Reading order

Start here, then [project-overview.md](project-overview.md), then [progress-tracker.md](progress-tracker.md) for current status. After that, read only the doc the task needs:

- Building a feature: [product-scope.md](product-scope.md) for what it does, then [architecture.md](architecture.md) for how.
- Touching the UI: [ui-tokens.md](ui-tokens.md), then [ui-rules.md](ui-rules.md), then [ui-registry.md](ui-registry.md).
- Running or releasing it: [development.md](development.md).
- Deciding what to build next: [build-plan.md](build-plan.md).

Never read every doc for a small task; the map above says which one has the answer.

## Keeping docs true

- A doc changes in the same commit as the code or decision it describes.
- Facts (commands, paths, versions) come from the verified code; fix the doc if it disagrees. Intent (what the product should do) comes from Blair; ask if unclear.
- Keep tracker logs to the latest 10 rows (5 sessions); move older rows to `docs/archive/progress-tracker-archive-YYYY-MM.md`.
