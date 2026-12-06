# Textarea

A multi-line text field with its label, help text, error message and an
optional character counter. Use it for free-form prose: feedback, descriptions,
reasons.

```bash
$ djangorocket add textarea
```

The template lands at `<templates_dir>/components/ui/textarea/textarea.html`.

## Usage

```django
{% include "components/ui/textarea/textarea.html" with name="feedback" label="Feedback" placeholder="Tell us what you'd like to see next." %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Required. The form field name. Also seeds the DOM id. |
| `label` | — | The visible label, tied to the control. |
| `value` | — | The current value. |
| `placeholder` | — | Hint shown while the control is empty. Never a substitute for label. |
| `help_text` | — | A line under the control, announced with it. |
| `error` | — | An error message. Marks the control invalid and colors its edge; help_text stays visible. |
| `required` | `False` | True marks the label with an asterisk and sets the required attribute. |
| `disabled` | `False` | True dims the control and takes it out of the tab order. |
| `rows` | `4` | Visible lines before the field scrolls. The reader can drag it taller. |
| `maxlength` | — | Maximum number of characters. Adds a live counter under the field. |
| `readonly` | `False` | True keeps the value selectable but not editable. |
| `textarea_id` | `"id_<name>"` | DOM id of the control. Matches Django's form ids by default. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

### From a Django form field

The props line up with a bound field, so a form renders without restating its
labels or errors:

```django
{% include "components/ui/textarea/textarea.html" with name=form.feedback.html_name textarea_id=form.feedback.id_for_label label=form.feedback.label value=form.feedback.value help_text=form.feedback.help_text error=form.feedback.errors.0 required=form.feedback.field.required %}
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
- **Counter.** With `maxlength`, the count under the field follows every
  keystroke. It is hidden from screen readers, which already enforce and
  announce the limit through the attribute.
- **Resize.** Vertical only, so the field never breaks out of its column.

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
| `--font-mono` | `"Geist Mono", ui-monospace, monospace` | — | shortcuts and code |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
