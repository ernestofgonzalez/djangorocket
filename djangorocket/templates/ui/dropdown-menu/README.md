# Dropdown menu

A button that opens a short list of actions or destinations. Use it for the
account menu and for row actions that do not fit inline.

```bash
$ djangorocket add dropdown-menu
```

The template lands at `<templates_dir>/components/ui/dropdown-menu/dropdown-menu.html`.

## Usage

```django
{% include "components/ui/dropdown-menu/dropdown-menu.html" with label="My account" heading=user.email items=account_items %}
```

`items` is a list of mappings:

```python
account_items = [
    {"label": "Account", "href": reverse("account"), "shortcut": "⌘A"},
    {"label": "Billing", "href": reverse("billing")},
    {"label": "Team (coming soon)", "disabled": True},
    {"separator": True},
    {"label": "Log out", "action": reverse("logout"), "destructive": True},
]
```

An item with `action` is a POST form carrying the CSRF token, which is what
Django's `LogoutView` and anything else that changes state should receive.

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `label` | — | Required. The trigger's text. |
| `items` | — | Required. The menu entries. See the item keys below. |
| `heading` | — | A muted line at the top of the menu, e.g. the signed-in email. |
| `align` | `"start"` | "start" lines the menu up with the trigger's leading edge, "end" with its trailing edge — use "end" for a trigger at the right of the page. |
| `menu_id` | `"dropdown-menu"` | DOM id of the menu. Set it when a page has more than one. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

### Item keys

| Key | What it does |
| --- | --- |
| `label` | The entry's text. |
| `href` | Makes the entry a link. |
| `action` | Makes the entry a POST form to this URL, with the CSRF token. Use it for anything that changes state. |
| `shortcut` | A keyboard hint shown at the end of the row. Display only: bind the key yourself. |
| `destructive` | True colors the entry as destructive. |
| `disabled` | True dims the entry and takes it out of the arrow-key ring. |
| `separator` | True draws a rule instead of an entry. |

## Behaviour

- **Open and close.** Click, Enter, Space or ↓ on the trigger opens the menu
  and moves focus to the first entry. Escape, Tab, a click outside or choosing
  an entry closes it; Escape returns focus to the trigger.
- **Keyboard.** ↓/↑ move through the entries and wrap; Home and End jump to
  first and last. Disabled entries are skipped.
- **Semantics.** The trigger carries `aria-haspopup="menu"` and
  `aria-expanded`; the list is `role="menu"` with `role="menuitem"` entries.
- **Placement.** The menu drops below the trigger and keeps to the viewport
  width on a narrow screen. It does not flip above; give it room, or place the
  trigger high in the layout.
- **No motion.** It opens and closes at once.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-surface` | `#ffffff` | `#111111` | raised surfaces |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-divider` | `#e5e5e5` | `#262626` | rules and outlines |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--shadow-lg` | `0 12px 32px rgba(0, 0, 0, 0.12)` | `0 12px 32px rgba(0, 0, 0, 0.55)` | the lift under floating surfaces |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--font-mono` | `"Geist Mono", ui-monospace, monospace` | — | shortcuts and code |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
