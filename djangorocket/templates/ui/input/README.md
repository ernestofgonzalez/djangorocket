# Input

A single-line text field with its label, help text and error message. Use it
for short free-form values: names, emails, URLs, search terms.

```bash
$ djangorocket add input
```

The template lands at `<templates_dir>/components/ui/input/input.html`.

## Usage

```django
{% include "components/ui/input/input.html" with name="email" label="Email" type="email" placeholder="you@example.com" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Required. The form field name. Also seeds the DOM id. |
| `type` | `"text"` | Any single-line input type: "email", "password", "url", "search", "number", "tel". |
| `label` | — | The visible label, tied to the control. |
| `value` | — | The current value. |
| `placeholder` | — | Hint shown while the control is empty. Never a substitute for label. |
| `help_text` | — | A line under the control, announced with it. |
| `error` | — | An error message. Marks the control invalid and colors its edge; help_text stays visible. |
| `required` | `False` | True marks the label with an asterisk and sets the required attribute. |
| `disabled` | `False` | True dims the control and takes it out of the tab order. |
| `readonly` | `False` | True keeps the value selectable but not editable. |
| `autocomplete` | — | The autocomplete token, e.g. "email" or "current-password". |
| `maxlength` | — | Maximum number of characters. |
| `input_id` | `"id_<name>"` | DOM id of the control. Matches Django's form ids by default. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### From a Django form field

The props line up with a bound field, so a form renders without restating its
labels or errors:

```django
{% include "components/ui/input/input.html" with name=form.email.html_name input_id=form.email.id_for_label label=form.email.label value=form.email.value help_text=form.email.help_text error=form.email.errors.0 required=form.email.field.required %}
```

## Behaviour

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

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
