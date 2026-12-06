# Select

A labelled dropdown for picking one value from a list. It styles the native
select, so the option list, type-ahead and the mobile picker are the platform's
own.

```bash
$ djangorocket add select
```

The template lands at `<templates_dir>/components/ui/select/select.html`.

## Usage

```django
{% include "components/ui/select/select.html" with name="plan" label="Plan" options=plan_options value="pro" %}
```

`options` is a list of mappings, or the `(value, label)` pairs Django uses for
`choices`:

```python
plan_options = [
    {"value": "starter", "label": "Starter"},
    {"value": "pro", "label": "Pro"},
    {"value": "enterprise", "label": "Enterprise (contact us)", "disabled": True},
]

# or straight from a model field
plan_options = Subscription._meta.get_field("plan").choices
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Required. The form field name. Also seeds the DOM id. |
| `options` | — | Required. The choices. See the option keys below. |
| `label` | — | The visible label, tied to the control. |
| `value` | — | The selected option's value. |
| `placeholder` | — | An empty first option, e.g. "Select a plan". Shown muted until a real option is picked. |
| `help_text` | — | A line under the control, announced with it. |
| `error` | — | An error message. Marks the control invalid and colors its edge. |
| `required` | `False` | True marks the label with an asterisk and sets the required attribute. |
| `disabled` | `False` | True dims the control and takes it out of the tab order. |
| `select_id` | `"id_<name>"` | DOM id of the control. Matches Django's form ids by default. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Option keys

| Key | What it does |
| --- | --- |
| `value` | Required. Submitted with the form. A (value, label) pair works too. |
| `label` | Required. The text shown. |
| `disabled` | True greys the option out and makes it unselectable. Mappings only. |

### From a Django form field

The props line up with a bound field, so a form renders without restating its
labels or errors:

```django
{% include "components/ui/select/select.html" with name=form.plan.html_name select_id=form.plan.id_for_label options=form.plan.field.choices label=form.plan.label value=form.plan.value help_text=form.plan.help_text error=form.plan.errors.0 required=form.plan.field.required %}
```

## Behaviour

- **Native control.** The closed field is drawn by the kit; the open list is
  the browser's, so keyboard type-ahead, the iOS and Android pickers and
  assistive tech all behave as they do everywhere else.
- **Placeholder.** While the empty option is selected the field reads muted,
  the way an empty input does.
- **Label.** A real `<label for>`, so clicking it focuses the control and
  screen readers announce it.
- **Help and error.** Both are wired through `aria-describedby`; an error also
  sets `aria-invalid`. The error is text as well as color, so it never depends
  on red alone.
- **Focus.** The edge darkens and a 3px ring appears. In forced-colors mode the
  ring becomes a system outline.
- **Touch.** On a coarse pointer the control grows to 44px and its text to
  16px, which keeps iOS from zooming the page on focus.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--radius-md` | `8px` | — | corners |
| `--color-surface` | `#ffffff` | `#111111` | raised surfaces |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
