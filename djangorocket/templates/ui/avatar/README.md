# Avatar

A person or workspace, shown as a photo, as initials when there is no photo,
and as a generic glyph when there is neither.

```bash
$ djangorocket add avatar
```

The template lands at `<templates_dir>/components/ui/avatar/avatar.html`.

## Usage

```django
{% include "components/ui/avatar/avatar.html" with name=user.get_full_name src=user.avatar_url %}
```

## Props

| Prop | Default | What it does |
| --- | --- | --- |
| `name` | — | Who it is. Becomes the accessible name, and its first two letters are the initials when none are given. |
| `src` | — | Image URL. Leave it off to fall back to initials. |
| `initials` | — | One or two characters shown when there is no image, e.g. "AK". Also used for an overflow count such as "+3". |
| `size` | `"md"` | "xs" (24px), "sm" (32px), "md" (40px) or "lg" (48px). |
| `shape` | `"circle"` | "circle" for people, "square" for workspaces and organisations. |
| `solid` | `False` | True fills the fallback with the primary color, for a workspace mark. |
| `muted` | `False` | True quiets the fallback, for an overflow count at the end of a group. |
| `status` | — | A corner mark: "online", "busy" or "offline". |
| `status_label` | status | How the status is announced. |
| `alt` | name | Alternative text for the image. Pass an empty string when the name is printed beside the avatar. |
| `extra_classes` | — | Appended to the class list, as a layout hook. |
| `omit_assets` | `False` | True skips the `<style>` block. Pass it on every include after the first one on a page. |

### Groups

Wrap several in `dr-avatar-group` to overlap them; finish with a muted count:

```django
<div class="dr-avatar-group">
    {% for member in members|slice:":3" %}
        {% include "components/ui/avatar/avatar.html" with name=member.name src=member.avatar_url size="sm" omit_assets=forloop.counter0 %}
    {% endfor %}
    {% include "components/ui/avatar/avatar.html" with initials="+3" name="3 more members" size="sm" muted=True omit_assets=True %}
</div>
```

## Behaviour

- **Fallback chain.** Image, then `initials`, then the first two letters of
  `name`, then a person glyph. A broken image URL shows the alt text; check the
  URL server-side if that matters.
- **Accessible name.** The image carries `alt`; the fallbacks are an `img` role
  named by `name`. Pass `alt=""` when the name is already printed next to it,
  so it is not read twice.
- **Status.** Online is a filled dot, busy a filled dot in the danger color
  with a bar, offline a hollow ring, so the three differ in shape as well as
  hue.

## Theming

Colors, type and corners come from the design-system custom properties, each
with a fallback baked in, so the component looks right on a page that defines
none of them and follows the theme on a page that does:

| Property | Falls back to | Dark fallback | Paints |
| --- | --- | --- | --- |
| `--color-text` | `#0a0a0a` | `#fafafa` | text |
| `--color-text-muted` | `#636363` | `#a1a1a1` | secondary text |
| `--color-muted` | `#f5f5f5` | `#1c1c1c` | hover and quiet fills |
| `--color-secondary` | `#f0f0f0` | `#262626` | soft fills |
| `--color-surface` | `#ffffff` | `#111111` | raised surfaces |
| `--color-primary` | `#171717` | `#fafafa` | solid fills |
| `--color-primary-contrast` | `#fafafa` | `#0a0a0a` | text on a solid fill |
| `--color-success` | `#047857` | `#34d399` | positive marks |
| `--color-danger` | `#c81e1e` | `#f87171` | errors |
| `--font-body` | `"Geist", system-ui, sans-serif` | — | type |

Set them on `:root` (or on any ancestor) to retheme the component. The dark
fallbacks apply under an ancestor carrying `.dark` or `data-theme="dark"`. The
design sets Geist; load it, or point `--font-body` at your own face.
