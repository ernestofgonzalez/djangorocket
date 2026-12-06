# Breadcrumb

The path from the top of the site down to the current page, as links. Use it on
pages three or more levels deep, where the header alone no longer says where
the reader is.

```bash
$ djangorocket add breadcrumb
```

The template lands at `<templates_dir>/components/ui/breadcrumb/breadcrumb.html`.

## Usage

```django
{% include "components/ui/breadcrumb/breadcrumb.html" with items=crumbs %}
```

`items` runs from the top level to the current page. The last item is the
current page and is never a link:

```python
crumbs = [
    {"label": "Settings", "href": reverse("settings")},
    {"label": "Billing", "href": reverse("billing")},
    {"label": "Invoices"},
]
```

On a deep path, stand in for the middle levels with an ellipsis item:

```python
crumbs = [
    {"label": "Home", "href": "/"},
    {"ellipsis": True},
    {"label": "API keys", "href": reverse("api-keys")},
    {"label": "Production"},
]
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `items` | — | Required. The levels, top first. See the item keys below. |
| `label` | `"Breadcrumb"` | Accessible name of the navigation landmark. |
| `extra_classes` | — | Appended to the class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Item keys

| Key | What it does |
| --- | --- |
| `label` | The level's name. |
| `href` | Where the level links to. Ignored on the last item. |
| `ellipsis` | True renders an ellipsis standing in for levels left out. |
| `ellipsis_label` | How the ellipsis is announced. Defaults to "More levels". |

## Behaviour

- **Semantics.** A `<nav>` landmark holding an ordered list; the current page
  carries `aria-current="page"`. Separators are decorative and hidden from
  assistive tech.
- **Current page.** Set in the text color and a heavier weight, and not a link:
  it would only reload the page.
- **Wrapping.** A path too long for its line wraps between levels, never inside
  a label.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
