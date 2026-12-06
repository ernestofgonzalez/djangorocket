# Switch

An on/off control for a setting that applies as soon as it is flipped. Use a
checkbox instead when the choice only takes effect on submit.

```bash
$ djangorocket add switch
```

The template lands at `<templates_dir>/components/ui/switch/switch.html`.

## Usage

```django
{% include "components/ui/switch/switch.html" with name="security_alerts" label="Security alerts" description="Email me about new sign-ins." checked=True %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Required. The form field name. Also seeds the DOM id. |
| `label` | — | Required. Names the setting. Clicking it flips the switch. |
| `description` | — | A muted line under the label, announced with the switch. |
| `checked` | `False` | True renders the switch on. |
| `trailing` | `False` | True puts the switch at the end of the row with the text on the left — the settings-list layout. |
| `value` | `"on"` | Submitted with the form when the switch is on. |
| `error` | — | An error message under the text. |
| `disabled` | `False` | True dims it and takes it out of the tab order. |
| `switch_id` | `"id_<name>"` | DOM id of the switch. Matches Django's form ids by default. |
| `extra_classes` | — | Appended to the wrapper's class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Saving on change

The switch is a form control and ships no script. To apply the setting the
moment it flips, submit its form from the page:

```django
<form method="post" action="{% url 'notifications' %}">
    {% csrf_token %}
    {% include "components/ui/switch/switch.html" with name="security_alerts" label="Security alerts" checked=prefs.security_alerts trailing=True %}
</form>
<script>
    document.getElementById("id_security_alerts").addEventListener("change", function () {
        this.form.requestSubmit();
    });
</script>
```

## Behaviour

- **Native control.** A real checkbox with `role="switch"`, so it is announced
  as on or off, answers Space, and submits with the form.
- **State is not color alone.** On moves the thumb to the right as well as
  filling the track.
- **Motion.** The thumb slides over 120ms; with reduced motion it moves at
  once.
- **Focus.** A 3px ring around the track. In forced-colors mode it reverts to
  the system checkbox.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
