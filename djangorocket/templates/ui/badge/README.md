# Badge

A small label for status, counts and categories. It describes the thing beside
it; it is not a control.

```bash
$ djangorocket add badge
```

The template lands at `<templates_dir>/components/ui/badge/badge.html`.

## Usage

```django
{% include "components/ui/badge/badge.html" with label="Active" variant="outline" dot="success" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `label` | — | Required. One or two words, sentence case. Never truncated. |
| `variant` | `"default"` | "default" (solid), "secondary" (soft fill), "outline" or "destructive". |
| `dot` | — | A leading status mark: "success", "danger", "neutral" or "hollow". Each has its own shape or fill, so the status does not rest on hue alone. |
| `mono` | `False` | True sets the label in the mono face with a squarer corner, for versions, ids and tech names. |
| `href` | — | Renders an `<a>` instead of a `<span>`, for a badge that links to a filtered view. |
| `extra_classes` | — | Appended to the class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Subscription status

The four dots map onto the states a Stripe subscription moves through:

```django
{% include "components/ui/badge/badge.html" with label="Active" variant="outline" dot="success" %}
{% include "components/ui/badge/badge.html" with label="Trialing" variant="outline" dot="hollow" omit_assets=True %}
{% include "components/ui/badge/badge.html" with label="Past due" variant="outline" dot="danger" omit_assets=True %}
{% include "components/ui/badge/badge.html" with label="Canceled" variant="outline" dot="neutral" omit_assets=True %}
```

## Behaviour

- **Not interactive.** A badge is a `<span>` with no role; it is read inline
  with the text around it. With `href` it becomes a link and gains a focus
  ring.
- **Status marks.** Success is a filled dot, hollow a ring, danger an
  exclamation mark and neutral a muted dot. The label always states the status
  in words.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-secondary` | `#f0f0f0` | `#262626` | soft fills |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-success` | `#047857` | `#34d399` | positive marks |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-danger-solid` | `#dc2626` | `#dc2626` | destructive fills |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--font-mono` | `"Geist Mono", ui-monospace, monospace` | — | shortcuts and code |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
