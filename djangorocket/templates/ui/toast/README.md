# Toast

Brief feedback that appears in a corner of the screen after an action and goes
away on its own. It renders Django's messages framework out of the box. Use an
alert for anything the reader has to act on.

```bash
$ djangorocket add toast
```

The template lands at `<templates_dir>/components/ui/toast/toast.html`.

## Usage

```django
{% include "components/ui/toast/toast.html" with messages=messages %}
```

Put the include once, near the end of `base.html`. Every message queued with
`django.contrib.messages` becomes a toast, and its level picks the variant:

```python
from django.contrib import messages

messages.success(request, "Changes saved")
messages.error(request, "Couldn't reach Stripe. Check your connection and try again.")
```

`messages` can also be a list of mappings, when a title and a description, or
an action, are needed:

```python
toasts = [
    {
        "title": "API key revoked",
        "description": "Requests using this key will now fail.",
        "action_label": "Undo",
        "action_href": reverse("api-key-restore", args=[key.pk]),
    },
]
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `messages` | — | The toasts to show on load: Django's messages, or a list of mappings with the keys below. Leave it off to render an empty region for script-raised toasts. |
| `duration` | `5000` | Milliseconds before a toast leaves on its own. 0 keeps toasts until dismissed. |
| `position` | `"bottom-right"` | "bottom-right", "bottom-left", "top-right" or "top-left". On a narrow screen toasts span the width. |
| `region_label` | `"Notifications"` | Accessible name of the region that holds the toasts. |
| `dismiss_label` | `"Dismiss"` | Accessible name of each toast's close button. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

### Message keys

| Key | What it does |
| --- | --- |
| `title` | The message. A Django message's text is used as the title. |
| `description` | A muted second line. |
| `variant` | "default", "success" or "error". A Django message uses its level tag, so messages.success and messages.error map straight across; info, warning and debug read as default. |
| `action_label` | Label of a link at the end of the toast, e.g. "Undo". Needs action_href. |
| `action_href` | Where the action goes. |

## From script

```js
drToast.show({ title: "Changes saved", variant: "success" });
drToast.show({
    title: "Couldn't reach Stripe",
    description: "Check your connection and try again.",
    variant: "error",
    duration: 0,
});
```

`show` returns the toast element. Text is inserted as text, never as markup.

## Behaviour

- **Timing.** A toast leaves after `duration`. The clock pauses while the
  pointer is over the stack or focus is inside it, so a toast is never pulled
  from under a reader. Errors and toasts with an action never time out: they
  stay until dismissed.
- **Announcement.** Errors are `role="alert"`, everything else `role="status"`,
  so toasts raised from script are read out without taking focus.
- **Meaning is not color alone.** Success carries a check and error a warning
  mark, beside the text.
- **Dismissal.** Every toast has a close button. Toasts never cover the whole
  viewport and never take focus.
- **Motion.** None: toasts appear and leave at once.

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
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-success` | `#047857` | `#34d399` | positive marks |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--shadow-lg` | `0 12px 32px rgba(0, 0, 0, 0.12)` | `0 12px 32px rgba(0, 0, 0, 0.55)` | the lift under floating surfaces |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
