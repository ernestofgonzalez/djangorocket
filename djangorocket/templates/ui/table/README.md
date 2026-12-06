# Table

Rows of records with the same fields, for comparing and scanning: API keys,
invoices, members. It scrolls sideways inside its own box on a narrow screen.

```bash
$ djangorocket add table
```

The template lands at `<templates_dir>/components/ui/table/table.html`.

## Usage

```django
{% include "components/ui/table/table.html" with columns=key_columns rows=key_rows caption="API keys" %}
```

`columns` describes the header; each row is a list of cells in the same order:

```python
key_columns = [
    "Name",
    {"label": "Key", "mono": True, "muted": True},
    {"label": "Created", "muted": True},
    {"label": "Requests", "align": "end"},
]
key_rows = [
    ["Production", "sk_••••4f2a", "12 Nov 2026", "18,204"],
    ["Staging", "sk_••••9c1e", "3 Oct 2026", "912"],
]
```

A cell is printed as given, so plain values are escaped. To put a badge or a
button in a cell, render it in the view and mark it safe:

```python
from django.template.loader import render_to_string

status = render_to_string(
    "components/ui/badge/badge.html",
    {"label": "Active", "variant": "outline", "dot": "success", "omit_assets": True},
)
key_rows = [["Production", "sk_••••4f2a", "12 Nov 2026", status]]
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `columns` | — | Required. The header cells, in order: a string, or a mapping with the keys below. |
| `rows` | — | Required. A list of rows; each row is a list of cells in column order. |
| `caption` | — | Names the table for screen readers and is shown as its title bar. Give one whenever the page has more than one table. |
| `caption_hidden` | `False` | True keeps the caption for screen readers and hides it from view, when a heading already names the table. |
| `empty_text` | `"Nothing to show yet."` | Shown in place of the rows when there are none. |
| `dense` | `False` | True tightens rows from 48px to 40px, for long lists. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Column keys

| Key | What it does |
| --- | --- |
| `label` | Required. The header text. |
| `align` | "end" right-aligns the column, for numbers and row actions. |
| `mono` | True sets the column's cells in the mono face, for ids and keys. |
| `muted` | True sets the column's cells in the secondary text color. |
| `wrap` | True lets the column's cells wrap, for descriptions and other prose. Every other cell stays on one line. |

## Behaviour

- **Semantics.** A real `<table>` with `<th scope="col">` headers and a
  `<caption>`, so a screen reader announces the column with each cell.
- **Narrow screens.** Cells stay on one line and the table scrolls sideways
  inside its bordered box; the page itself never scrolls horizontally. The box
  is focusable so it can be scrolled from the keyboard.
- **Hover.** Rows tint under a fine pointer, to help the eye track across wide
  rows.
- **Empty.** With no rows, one full-width cell carries `empty_text` so the
  table never renders as a bare header.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-bg` | `#ffffff` | `#0a0a0a` | the page ground |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-divider` | `#e5e5e5` | `#262626` | rules and outlines |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--font-mono` | `"Geist Mono", ui-monospace, monospace` | — | shortcuts and code |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
