# Dialog

A modal window that interrupts the page to ask for a decision or a small piece
of input. Use it for confirmations that are hard to undo; keep everything else
in the page.

```bash
$ djangorocket add dialog
```

The template lands at `<templates_dir>/components/ui/dialog/dialog.html`.

## Usage

```django
{% include "components/ui/dialog/dialog.html" with dialog_id="cancel-plan" title="Cancel subscription?" description="Your plan stays active until the end of the billing period." confirm_label="Cancel subscription" confirm_variant="destructive" cancel_label="Keep plan" form_action=cancel_url %}
```

The dialog renders closed. Any element carrying `data-dr-dialog-open` with the
dialog's id opens it:

```django
<button type="button" data-dr-dialog-open="cancel-plan">Cancel plan</button>
```

With `form_action`, the footer is a POST form carrying the CSRF token and the
confirm button submits it, which is how a destructive action should reach the
server. Without it, pass `confirm_href` for a link, or neither and listen for
the confirm click:

```js
document.getElementById("cancel-plan").addEventListener("dr-dialog:confirm", function () {
    // the reader pressed the confirm button
});
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `dialog_id` | — | Required. DOM id of the dialog. Triggers name it in data-dr-dialog-open. |
| `title` | — | Required. What is being asked, as a question or a short statement. |
| `description` | — | The consequence, in a sentence or two. |
| `body` | — | Extra content between the description and the buttons. Mark it safe to pass markup. |
| `confirm_label` | `"Confirm"` | Label of the button that goes ahead. Say what it does: "Delete project", not "OK". |
| `confirm_variant` | `"primary"` | "primary" or "destructive". |
| `cancel_label` | `"Cancel"` | Label of the button that backs out. |
| `form_action` | — | URL the footer form POSTs to. The confirm button becomes its submit button. |
| `confirm_name` | — | With form_action: a name submitted with the confirm button. |
| `confirm_value` | — | With form_action: the value submitted with confirm_name. |
| `confirm_href` | — | Renders the confirm button as a link, for a confirmation that only navigates. |
| `open` | `False` | True opens the dialog as soon as the page loads. |
| `close_label` | `"Close"` | Accessible name of the corner close button. |
| `omit_assets` | `False` | True skips the `<style>`/`<script>` block. Pass it on every include after the first one on a page. |

## From script

```js
drDialog.open("cancel-plan");
drDialog.close("cancel-plan");
```

## Behaviour

- **Native modal.** A `<dialog>` opened with `showModal()`: the rest of the
  page is inert, focus is held inside, Escape closes it, and focus returns to
  the element that opened it.
- **Dismissal.** The corner button, the cancel button, Escape and a click on
  the backdrop all close it without confirming.
- **Order.** Cancel comes first and confirm last, so the reader meets the safe
  choice before the consequential one. On a narrow screen the buttons stack
  full width with confirm on top.
- **Naming.** The dialog is labelled by its title and described by its
  description.
- **No motion.** It appears and disappears at once.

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
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-danger-solid` | `#dc2626` | `#dc2626` | destructive fills |
| `--color-ring` | `rgba(10, 10, 10, 0.14)` | `rgba(250, 250, 250, 0.2)` | the focus ring |
| `--shadow-lg` | `0 12px 32px rgba(0, 0, 0, 0.12)` | `0 12px 32px rgba(0, 0, 0, 0.55)` | the lift under floating surfaces |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |
| `--radius-md` | `8px` | — | corners |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
