# Radio group

A set of options where exactly one can be chosen, all visible at once. Use it
for two to five choices; reach for a select when there are more.

```bash
$ djangorocket add radio-group
```

The template lands at `<templates_dir>/components/ui/radio-group/radio-group.html`.

## Usage

```django
{% include "components/ui/radio-group/radio-group.html" with name="interval" legend="Billing interval" options=interval_options value="monthly" %}
```

`options` is a list of mappings, or the `(value, label)` pairs Django uses for
`choices`:

```python
interval_options = [
    {"value": "monthly", "label": "Monthly"},
    {"value": "yearly", "label": "Yearly", "description": "Two months free."},
    {"value": "lifetime", "label": "Lifetime (unavailable)", "disabled": True},
]
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Required. The form field name every option shares. |
| `options` | — | Required. The choices. See the option keys below. |
| `legend` | — | The group's label, announced before each option. |
| `value` | — | The selected option's value. |
| `card` | `False` | True draws each option as an outlined card; the selected one gains a solid edge. |
| `inline` | `False` | True lays the options out in a row that wraps. |
| `error` | — | An error message under the group. |
| `required` | `False` | True requires a choice before the form submits. |
| `disabled` | `False` | True disables every option. |
| `group_id` | `"id_<name>"` | Prefix for the options' DOM ids. |
| `extra_classes` | — | Appended to the fieldset's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Option keys

| Key | What it does |
| --- | --- |
| `value` | Required. Submitted with the form. A (value, label) pair works too. |
| `label` | Required. The text beside the dot. |
| `description` | A muted line under the label. Mappings only. |
| `disabled` | True dims this option and makes it unselectable. Mappings only. |

## Behaviour

- **Native controls.** Real `<input type="radio">` elements in a `<fieldset>`,
  so the arrow keys move the selection, Tab enters and leaves the group once,
  and the form submits the value with no script.
- **Whole row is the target.** Each option is a `<label>` wrapping its dot and
  text, so a click anywhere on it selects it.
- **Card style.** The selected card is marked by its edge and fill as well as
  the dot.
- **Focus.** A 3px ring around the dot. In forced-colors mode the dots revert
  to the system radio.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-divider` | `#e5e5e5` | `#262626` | rules and outlines |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
