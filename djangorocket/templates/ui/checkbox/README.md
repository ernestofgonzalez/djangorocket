# Checkbox

A labelled box for a yes/no choice that takes effect when the form is
submitted. Use a switch instead when the change applies immediately.

```bash
$ djangorocket add checkbox
```

The template lands at `<templates_dir>/components/ui/checkbox/checkbox.html`.

## Usage

```django
{% include "components/ui/checkbox/checkbox.html" with name="terms" label="Accept terms and conditions" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Required. The form field name. Also seeds the DOM id. |
| `label` | — | Required. The text beside the box. Clicking it toggles the box. |
| `description` | — | A muted line under the label, announced with the box. |
| `checked` | `False` | True renders the box ticked. |
| `indeterminate` | `False` | True renders the mixed state, for a parent whose children are partly ticked. Clears on the first click. |
| `value` | `"on"` | Submitted with the form when the box is ticked. |
| `card` | `False` | True draws an outlined card around the box and its text. |
| `error` | — | An error message under the text. Marks the box invalid. |
| `required` | `False` | True sets the required attribute. |
| `disabled` | `False` | True dims it and takes it out of the tab order. |
| `checkbox_id` | `"id_<name>"` | DOM id of the box. Matches Django's form ids by default. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

### A list of options

Each include is one box. For a set that submits as a list, give them the same
`name`, distinct values and distinct ids:

```django
{% for topic in topics %}
    {% include "components/ui/checkbox/checkbox.html" with name="topics" value=topic.slug label=topic.name checkbox_id="id_topics_"|add:topic.slug omit_assets=True %}
{% endfor %}
```

## Behaviour

- **Native control.** A real `<input type="checkbox">` drawn by the kit, so it
  submits with the form, answers Space, and reports its state to assistive tech
  with no script.
- **Indeterminate.** The mixed state has no HTML attribute, so the bundled
  script sets it on load for boxes rendered with `indeterminate=True`.
- **Focus.** A 3px ring around the box. In forced-colors mode the box reverts
  to the system checkbox so its state stays visible.
- **Touch.** On a coarse pointer the box carries a 44px hit area outside its
  16px drawing.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-divider` | `#e5e5e5` | `#262626` | rules and outlines |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
