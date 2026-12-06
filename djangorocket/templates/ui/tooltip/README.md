# Tooltip

A short label that appears beside a control on hover and on keyboard focus. Use
it to name an icon-only button or to say why a control is unavailable; never
for anything the reader must see to finish the task.

```bash
$ djangorocket add tooltip
```

The template lands at `<templates_dir>/components/ui/tooltip/tooltip.html`.

## Usage

```django
{% include "components/ui/tooltip/tooltip.html" with label="Search" text="Search everything" shortcut="⌘K" side="right" %}
```

By default the tooltip renders its own outline button from `label`. To attach
it to something else — an icon-only button, a link — pass that markup as
`trigger_html`, marked safe, and point its `aria-describedby` at the tooltip's
id:

```python
copy_button = mark_safe(
    '<button type="button" class="icon-button" aria-label="Copy API key" '
    'aria-describedby="copy-key-tip">…</button>'
)
```

```django
{% include "components/ui/tooltip/tooltip.html" with trigger_html=copy_button text="Copy API key" tooltip_id="copy-key-tip" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `text` | — | Required. The tooltip's content: a few words, no punctuation needed. |
| `label` | — | Text of the built-in trigger button. Give this or trigger_html. |
| `trigger_html` | — | Your own trigger markup, used instead of the built-in button. Mark it safe. |
| `side` | `"top"` | "top", "right", "bottom" or "left" of the trigger. |
| `shortcut` | — | A keyboard hint shown after the text. Display only: bind the key yourself. |
| `disabled` | `False` | True disables the built-in trigger. The tooltip still shows on hover, to explain why. |
| `tooltip_id` | `"tooltip"` | DOM id of the tooltip. Set it when a page has more than one. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

## Behaviour

- **Hover and focus.** It shows when the pointer rests on the trigger or
  keyboard focus lands on it, and stays while the pointer moves onto the
  tooltip itself.
- **Dismissal.** Escape hides it without moving focus; it comes back the next
  time the trigger is hovered or focused.
- **Semantics.** `role="tooltip"`, referenced from the trigger by
  `aria-describedby`, so it is read after the trigger's own name.
- **Touch.** There is no hover on a touch screen; the tooltip shows while the
  trigger has focus after a tap. Do not rely on it there — give icon-only
  buttons an `aria-label` and keep essential text in the page.
- **No motion.** It appears and disappears at once.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--font-mono` | `"Geist Mono", ui-monospace, monospace` | — | shortcuts and code |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
