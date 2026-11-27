# UI tokens

## Design direction

Calm and utilitarian: a single readable column of tasks, generous spacing, soft borders, almost no shadow. It avoids the generic AI-app look on purpose: no purple-to-blue gradient hero, no centered hero over a card grid (this app has no hero at all, just a header), and no default unstyled system look (a deliberate type scale and spacing rhythm instead of browser defaults). Fonts are the OS's own system font stack, not a web font, to keep the page at zero extra network requests.

## Colors

Semantic tokens. Priority and overdue always pair color with a text label or icon (P4 in project-overview.md), never color alone.

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--color-bg` | `#f7f7f5` | `#15181a` | Page background |
| `--color-surface` | `#ffffff` | `#1e2225` | Cards: add-task form, edit panel |
| `--color-text` | `#1b1b18` | `#e9e9e4` | Body text |
| `--color-text-muted` | `#6b6b63` | `#a0a39d` | Secondary text, done-task text, notes line |
| `--color-border` | `#e0ded8` | `#32373a` | All borders (1px, soft) |
| `--color-accent` | `#2f6f5e` | `#5fd3b5` | Primary button, focus ring, active chip |
| `--color-accent-contrast` | `#ffffff` | `#0b1b17` | Text/icon on top of `--color-accent` |
| `--color-success` | `#2f7a3d` | `#6fcf7e` | Done indicator |
| `--color-danger` | `#b3261e` | `#ff6b61` | Delete action, overdue badge, error banner |
| `--color-warning` | `#9a6b00` | `#e0b64f` | High-priority badge |

## Contrast rules

Body text stays at or above 4.5:1 against its background in both themes. Large text and the borders of inputs/controls stay at or above 3:1. Decorative dividers (the `--color-border` token) stay soft and are never the only way information is shown.

## Typography

System font stack: `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`.

| Token | Value | Use |
| --- | --- | --- |
| `--font-size-sm` | `0.875rem` | Notes line, metadata |
| `--font-size-base` | `1rem` | Body text, task titles |
| `--font-size-md` | `1.125rem` | Section headings |
| `--font-size-lg` | `1.25rem` | App title |
| `--font-weight-normal` | `400` | Body |
| `--font-weight-medium` | `500` | Buttons, labels |
| `--font-weight-bold` | `700` | App title |
| `--line-height-base` | `1.5` | Body text |

## Spacing

| Token | Value |
| --- | --- |
| `--space-1` | `4px` |
| `--space-2` | `8px` |
| `--space-3` | `12px` |
| `--space-4` | `16px` |
| `--space-5` | `24px` |
| `--space-6` | `32px` |
| `--space-7` | `48px` |

## Radius

| Token | Value |
| --- | --- |
| `--radius-sm` | `4px` |
| `--radius-md` | `8px` |
| `--radius-lg` | `12px` |

## Borders and elevation

One border token: `--border-width: 1px` solid `var(--color-border)`, used everywhere a border is needed. At most two shadow levels, flat by default: task rows have no shadow; only the add-task form and the edit panel get `--shadow-sm`. No `--shadow-md` is used in v1; reserved for a future modal if one is ever added.

| Token | Value |
| --- | --- |
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.08)` |

## Focus

Every interactive element gets a visible `2px solid var(--color-accent)` ring with `2px` offset, shown only on `:focus-visible` (not on mouse click).

## Motion

| Token | Value |
| --- | --- |
| `--duration-fast` | `120ms` |
| `--duration-base` | `200ms` |

Entrances ease-out, exits ease-in. Honor `prefers-reduced-motion: reduce` by disabling list-item transitions for users who set it.

## Layout sizes and breakpoints

Mobile-first, `min-width` queries only:

| Tier | Width |
| --- | --- |
| base | phones, no query |
| `sm` | 640px |
| `md` | 768px |
| `lg` | 1024px |
| `xl` | 1280px |
| `2xl` | 1536px (likely unused at this app's single-column width) |

Content max-width: `720px`, centered, on `md` and above. This is a list, not a dashboard, so no extra columns appear at wider sizes.

## Layers

| Token | Value | Use |
| --- | --- | --- |
| `--z-base` | `0` | Normal content |
| `--z-sticky-header` | `10` | The header bar |
| `--z-modal` | `50` | Edit panel, if built as an overlay |
| `--z-toast` | `60` | Reserved, unused in v1 (no toasts) |

## Icons

One inline SVG sprite, defined once in `index.html`, referenced with `<use>`. Icons: check, pencil, trash, sun, moon, search, filter. Sizes: `--icon-size-sm: 16px`, `--icon-size-md: 20px`, `--icon-size-lg: 24px`.

## Charts

Not applicable; this app has no charts.

## Themes

Implemented as `[data-theme="light"]` and `[data-theme="dark"]` attributes on `<html>`, each redefining the color tokens above as CSS custom properties. Components and JS never branch on theme; only the attribute and the saved preference change (see architecture.md flow 7).
