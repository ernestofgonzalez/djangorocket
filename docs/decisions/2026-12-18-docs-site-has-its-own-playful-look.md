# The docs site has its own playful, pixel-art look, apart from the UI kit's neutral one

**Date:** 2026-12-18
**Who:** the project owner, who asked for the redesign and set its direction in
two steps: first "more playful", taking cues from PostHog's website; then, on
seeing that, "more pixelated; I like pixel art". The details below were worked
out on the `docs/playful-theme` branch and are the first pass, not yet
reviewed; revisit any of them the owner changes.

## Context

djangorocket.com was stock Furo: blue links on white, nothing that said whose
docs they were. The UI kit a generated project ships with is deliberately
neutral (see `2026-12-06-ui-kit-neutral-look.md`), because it becomes someone
else's product. The docs site is Django Rocket's own surface and has no such
constraint.

## Decision

- **Two looks, on purpose.** The kit stays neutral. The docs site is warm,
  playful and pixelated. Neither is a bug in the other.
- **What was taken from PostHog is the manner, not the assets:** a warm paper
  background instead of white, olive-tinted ink instead of grey, one hot colour
  kept for actions, solid fills with no gradients or soft shadows, buttons that
  visibly press, and a mascot in the margin. The palette, the type, the rocket
  and every line of copy are our own.
- **The interface is an 8-bit game's.** Nothing has a round corner. A frame is
  one interface pixel (2px) thick with its corner pixel left out, drawn as a
  shadow around the box rather than as a border. Rules are dotted or
  checkerboard backgrounds, not dashed borders.
- **Anything that presses has a lip.** Buttons, cards that are links, the
  previous/next keys, checkboxes and the copy button stand on a hard edge of
  their own darker shade and sink into it when pressed. Anything that does not
  press is flat.
- **Headings are pixel type; reading text is not.** Headings, buttons and small
  labels are set in Jersey 10 and Jersey 15, one design on a coarse and a fine
  grid, only at sizes where a font pixel is a whole number of screen pixels.
  Running text and code stay in Geist and Geist Mono, the faces the kit uses,
  because a page of pixel type is tiring to read. All four are served from the
  repo under the SIL Open Font License; the site calls no third-party host.
- **Our drawings are sprites.** The rocket, the brand mark, the favicon, the
  cards' icons and the checkbox tick are pixel art, written as rows of
  characters in the templates (`docs/_templates/rocket/sprite.html`) and shown
  at a whole number of screen pixels per sprite pixel.
- **Things move in steps.** No easing: a press is one frame, the rocket's
  launch is eight, its flame has two.
- **Furo stays underneath.** It keeps doing the sidebar, search, the mobile
  drawers and the light/dark switch. `docs/_static/css/rocket.css` reskins it
  through custom properties. Furo's own small icons (search, the theme switch,
  the note glyphs) are left as they are.
- **The home page is a landing page**, drawn by `docs/_templates/landing.html`.
  Its former content is `getting-started.rst`.

## What this rules out

- Restyling the docs site to match the kit's neutral look, or the kit to match
  the docs.
- Round corners, gradients, blurred shadows and eased transitions.
- Pixel type for running text, or at a size that puts a font pixel on a
  fraction of a screen pixel. Smooth vector art for a drawing of our own.
- A second colour for actions. Flame orange is the only one; the yellow beside
  it marks (selection, the heading you jumped to) and never acts, and the
  blue, green, amber and red tints belong to notes and their kind.
- A lip on something that is not pressable, or a pressable thing without one.
- Loading fonts, scripts or styles for the docs site from another host.
- Borrowing PostHog's own assets: its hedgehogs, logo, colours or copy.
