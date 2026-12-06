# Pagination

Links between the pages of a long list. It reads a Django `Page` object
directly, so a paginated view needs nothing but the include.

```bash
$ djangorocket add pagination
```

The template lands at `<templates_dir>/components/ui/pagination/pagination.html`.

## Usage

```django
{% include "components/ui/pagination/pagination.html" with page_obj=page_obj %}
```

`page_obj` is what `Paginator.get_page()` returns and what a `ListView` with
`paginate_by` puts in the context:

```python
class InvoiceListView(ListView):
    model = Invoice
    paginate_by = 20
```

To keep filters and search terms across pages, pass the rest of the query
string in `query`, ending with `&`:

```django
{% include "components/ui/pagination/pagination.html" with page_obj=page_obj query="q=stripe&status=paid&" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `page_obj` | — | Required. A Django Page: the current page and its paginator. |
| `simple` | `False` | True shows "Page 2 of 10" with previous and next only, for tight spaces and long lists. |
| `query` | — | Query string kept on every link, ending with "&" — e.g. "q=stripe&". |
| `page_param` | `"page"` | Name of the page number's query parameter. |
| `previous_label` | `"Previous"` | Text of the previous-page link. |
| `next_label` | `"Next"` | Text of the next-page link. |
| `label` | `"Pagination"` | Accessible name of the navigation landmark. |
| `always_show` | `False` | True renders the component even when there is only one page. |
| `extra_classes` | — | Appended to the class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

## Behaviour

- **Which pages are listed.** The first page, the last page, and the current
  page with one neighbour each side; an ellipsis stands in for each run left
  out. The component never grows past nine cells however long the list.
- **One page.** With a single page there is nothing to navigate, so the
  component renders nothing unless `always_show` is set.
- **Semantics.** A `<nav>` landmark of links. The current page carries
  `aria-current="page"`; previous and next carry `rel="prev"` and `rel="next"`.
  At the ends, the unavailable link is plain dimmed text, not a dead link.
- **Current is not color alone.** The current page is outlined.
- **Narrow screens.** The row wraps rather than scrolling; use `simple` where
  even that is too much.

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
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
