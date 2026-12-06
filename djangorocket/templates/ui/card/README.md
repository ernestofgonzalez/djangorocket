# Card

A bordered surface that groups one subject: a heading, supporting content and
the actions that belong to it.

```bash
$ djangorocket add card
```

The template lands at `<templates_dir>/components/ui/card/card.html`.

## Usage

```django
{% include "components/ui/card/card.html" with title="Pro plan" description="Renews on 1 March." body=plan_summary footer=plan_actions %}
```

`body`, `footer` and `action` are printed as given, so plain text is escaped.
To pass markup, render it in the view with `render_to_string` and mark it safe.

### Writing the markup by hand

An include cannot wrap arbitrary content, so for a card that holds a form or
other includes, load the styles once and write the structure directly:

```django
{% include "components/ui/card/card.html" with assets_only=True %}

<div class="dr-card">
    <div class="dr-card__header">
        <div class="dr-card__heading">
            <h3 class="dr-card__title">Log in to your account</h3>
            <p class="dr-card__description">Enter your email to continue.</p>
        </div>
    </div>
    <div class="dr-card__body">
        {% include "components/ui/input/input.html" with name="email" label="Email" type="email" %}
    </div>
    <div class="dr-card__footer">
        {% include "components/ui/button/button.html" with label="Log in" type="submit" %}
    </div>
</div>
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `title` | — | The card's heading. |
| `description` | — | A muted line under the heading. |
| `action` | — | Content at the top-right of the header — a badge or a small button. Mark it safe to pass markup. |
| `body` | — | The main content. Mark it safe to pass markup. |
| `footer` | — | Content under a rule at the bottom, usually the card's actions. Mark it safe to pass markup. |
| `heading_level` | `3` | The heading tag the title sits in, so the card slots into the page outline. |
| `assets_only` | `False` | True writes the `<style>` block and no card, for pages that write the markup by hand. |
| `extra_classes` | — | Appended to the class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

## Behaviour

- **Structure.** Header, body and footer are optional and stack with one
  consistent gap; an absent part leaves no empty space.
- **Not a link.** A card is a container. Put the link on its title or on a
  button in the footer, so the target has a name.
- **Width.** It fills its container; set the width on the grid or column it
  sits in.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-surface` | `#ffffff` | `#111111` | raised surfaces |
| `--color-divider` | `#e5e5e5` | `#262626` | rules and outlines |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
