# Tabs

A row of labels that switches between views of the same subject. It works two
ways: as in-page tabs that swap panels, or as navigation between pages that
share a header, such as the settings pages.

```bash
$ djangorocket add tabs
```

The template lands at `<templates_dir>/components/ui/tabs/tabs.html`.

## Usage

```django
{% include "components/ui/tabs/tabs.html" with tabs=settings_tabs active="account" %}
```

### In-page panels

Each tab carries its panel's content:

```python
settings_tabs = [
    {"id": "account", "label": "Account", "body": account_panel},
    {"id": "email", "label": "Email", "body": email_panel},
    {"id": "usage", "label": "Usage", "disabled": True},
]
```

`body` is printed as given, so plain text is escaped. Render a panel with
`render_to_string` and mark it safe to pass markup.

### Navigation between pages

With `nav=True` the tabs are links and there are no panels: the active tab is
the current page, and the page's own content sits below.

```python
settings_tabs = [
    {"id": "account", "label": "Account", "href": reverse("settings-account")},
    {"id": "security", "label": "Security", "href": reverse("settings-security")},
    {"id": "billing", "label": "Billing", "href": reverse("settings-billing")},
]
```

```django
{% include "components/ui/tabs/tabs.html" with tabs=settings_tabs active="billing" nav=True variant="underline" label="Settings" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `tabs` | — | Required. The tabs, in order. See the tab keys below. |
| `active` | the first tab | The id of the selected tab. |
| `variant` | `"segmented"` | "segmented" (a filled track with a raised active tab) or "underline" (a rule with the active tab marked on it). |
| `nav` | `False` | True renders links between pages instead of in-page panels. |
| `label` | — | Accessible name of the tab list. Give one when the page has more than one. |
| `tabs_id` | `"tabs"` | Prefix for generated DOM ids. Set it when a page has more than one set of tabs. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

### Tab keys

| Key | What it does |
| --- | --- |
| `id` | Required. A short string, unique in the set. Matched against active and used in DOM ids. |
| `label` | Required. The tab's text. One or two words. |
| `body` | The panel's content, for in-page tabs. Mark it safe to pass markup. |
| `href` | The page the tab links to, with nav=True. |
| `disabled` | True dims the tab and takes it out of the arrow-key ring. |

## Behaviour

- **In-page.** Clicking a tab shows its panel and hides the others. ←/→ move
  between tabs and select as they go, wrapping at the ends; Home and End jump
  to first and last. Only the selected tab is in the tab order, and Tab moves
  from it into the panel.
- **Semantics.** `role="tablist"`, `role="tab"` with `aria-selected` and
  `aria-controls`, and `role="tabpanel"` labelled by its tab. In nav mode it is
  a `<nav>` of links with `aria-current="page"` on the active one.
- **Selected is not color alone.** The segmented active tab is raised with an
  edge; the underline active tab carries a 2px rule.
- **Overflow.** A tab list wider than its container scrolls sideways; labels
  never wrap or truncate.
- **No motion.** Panels swap at once.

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
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
