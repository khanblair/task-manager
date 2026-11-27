# Mobile

## What it is and why this approach

Not a native app, and not an installable PWA in v1 (no manifest, no service worker). It is the same responsive website, opened in a phone's browser. Reason: keep v1 minimal (see project-overview.md out-of-scope table); revisit installable/offline support later if it is actually wanted.

## How it differs from the web (desktop) version

No feature differs. Only the layout adapts: single column, full width, the add-task form's optional fields (notes/date/priority) stay collapsed behind "more details" by default, and filter chips wrap to a second row on narrow screens.

## Connecting, install, and pairing

No login, no backend, nothing to pair. "Installing" is just opening the URL. A user can add it to their home screen using the browser's own basic bookmark-shortcut feature; without a web app manifest it opens inside the browser, not full-screen. That is accepted for v1.

## Offline behavior

| Data | Cached for offline load? | Writable offline? | Sync on reconnect |
| --- | --- | --- | --- |
| The page itself (HTML/CSS/JS) | No (no service worker in v1) | n/a | n/a |
| Task data | Yes, once the page has loaded once (lives in `localStorage`) | Yes | Nothing to sync; there is no server |

Known limitation: if the phone has no network, the page cannot load for the first time or after its tab is fully closed and reopened fresh. Once loaded, task data keeps working offline because it never leaves the browser.

## Native features

None used: no camera, location, or push permission is requested anywhere in this app.

## Notifications

None in v1. Due-date reminders are listed in product-scope.md's roadmap, not committed.

## Screens and gestures

One screen. Standard scroll only. Swipe-to-delete is not implemented in v1; every destructive action goes through the visible delete button plus its confirm dialog, so no gesture is missing a button equivalent.

## Design rules

Tokens from [ui-tokens.md](ui-tokens.md). Safe-area padding (`env(safe-area-inset-*)`) at the top and bottom of the page, in both portrait and landscape, for notched phones. Touch targets at least 44x44px (checkboxes, buttons, and icon buttons are sized accordingly; see build-plan.md BP-3.3).

## Security

Not applicable: no secrets, no keychain or keystore use, no native app shell, just a normal webpage.

## Performance budgets

See [architecture.md](architecture.md) "Performance budgets."

## Code structure, development, release, tasks

Same as the desktop site; nothing mobile-specific to build or release separately. See [project-structure.md](project-structure.md), [development.md](development.md), and [build-plan.md](build-plan.md).
