# The docs site has its own playful look, apart from the UI kit's neutral one

**Date:** 2026-12-18
**Who:** the project owner, who asked for the redesign and set its direction:
"more playful", taking cues from PostHog's website. The details below were
worked out on the `docs/playful-theme` branch and are the first pass, not yet
reviewed; revisit any of them the owner changes.

## Context

djangorocket.com was stock Furo: blue links on white, nothing that said whose
docs they were. The UI kit a generated project ships with is deliberately
neutral (see `2026-12-06-ui-kit-neutral-look.md`), because it becomes someone
else's product. The docs site is Django Rocket's own surface and has no such
constraint.

## Decision

- **Two looks, on purpose.** The kit stays neutral. The docs site is warm and
  playful. Neither is a bug in the other.
- **What was taken from PostHog is the manner, not the assets:** a warm paper
  background instead of white, olive-tinted ink instead of grey, one hot colour
  kept for actions, solid fills with no gradients or soft shadows,
  buttons that visibly press, and a hand-drawn mascot in the margin. The
  palette, the type, the rocket and every line of copy are our own.
- **Anything that presses has a lip.** Buttons, cards that are links, the
  previous/next keys, checkboxes and the copy button stand on a hard edge of
  their own darker shade and sink into it when pressed. Anything that does not
  press is flat, inside a hairline.
- **Type:** Bricolage Grotesque for headings, Geist and Geist Mono for text and
  code, the same two faces the kit uses. All three are served from the repo
  under the SIL Open Font License; the site calls no third-party host.
- **Furo stays underneath.** It keeps doing the sidebar, search, the mobile
  drawers and the light/dark switch. `docs/_static/css/rocket.css` reskins it
  through custom properties.
- **The home page is a landing page**, drawn by `docs/_templates/landing.html`.
  Its former content is `getting-started.rst`.

## What this rules out

- Restyling the docs site to match the kit's neutral look, or the kit to match
  the docs.
- Gradients and blurred shadows.
- A second colour for actions. Flame orange is the only one; the yellow beside
  it marks (selection, the heading you jumped to) and never acts, and the
  blue, green, amber and red tints belong to notes and their kind.
- A lip on something that is not pressable, or a pressable thing without one.
- Loading fonts, scripts or styles for the docs site from another host.
- Borrowing PostHog's own assets: its hedgehogs, logo, colours or copy.
