# Alert

A message that sits in the page and stays there: a notice about the account, a
confirmation, a problem that needs fixing. Use a toast for feedback that should
go away on its own.

```bash
$ djangorocket add alert
```

The template lands at `<templates_dir>/components/ui/alert/alert.html`.

## Usage

```django
{% include "components/ui/alert/alert.html" with title="Payment failed" description="We couldn't charge your card. Update it to avoid losing access." variant="destructive" %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `title` | — | The message in a few words. Give at least one of title and description. |
| `description` | — | The detail: what happened and what to do about it. |
| `variant` | `"default"` | "default" (information), "success" or "destructive". Sets the icon, and for destructive the color of the edge and text. |
| `action_label` | — | Label of a link at the end of the alert, e.g. "Update card". Needs action_href. |
| `action_href` | — | Where the action goes. |
| `role` | — | The live-region role. Defaults to "alert" for destructive and "status" otherwise. |
| `extra_classes` | — | Appended to the class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

## Behaviour

- **Meaning is not color alone.** Each variant has its own icon — a circled i,
  a circled check, a warning triangle — and the title says what happened.
- **Announcement.** Destructive uses `role="alert"`, the others
  `role="status"`, so an alert swapped into the page by script is read out. One
  rendered with the page is read in document order like any other text.
- **Action.** The action is a link, placed last so it follows the message it
  acts on. Below 480px it sits under the message, in line with its text.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-bg` | `#ffffff` | `#0a0a0a` | the page ground |
| `--color-divider` | `#e5e5e5` | `#262626` | rules and outlines |
| `--color-input` | `#d4d4d4` | `#3a3a3a` | control borders |
| `--color-success` | `#047857` | `#34d399` | positive marks |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
