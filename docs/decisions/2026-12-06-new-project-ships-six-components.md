# A new project ships six UI components, and its landing page is built from them

**Date:** 2026-12-06
**Who:** decided while building DJA-1, under a brief to take it end to end without
asking. Not confirmed by the person who commissioned it; revisit if they disagree.
**Issue:** https://linear.app/archivero/issue/DJA-1
**Design:** https://claude.ai/artifact/PBQ9iZHk4KvmUHJKPEDT4J#artboard-Landing

## Context

The landing page of a generated project said the project was live and linked to
the docs. It showed nothing of the UI kit, which a user only met by running
`djangorocket add`. The brief was to showcase a handful of components there and
point to the documentation for the rest.

A page can only include a component that is already in the project, and `add`
runs after `init`. So "showcase on the landing page" forces a second question:
how do the components get into a project that has just been scaffolded?

## Decision

- **Six components ship pre-installed:** `alert`, `badge`, `button`, `card`,
  `input`, `switch`. They land in `src/templates/components/ui/`, exactly where
  `add` would put them, and are byte-for-byte what `add` renders.
- **They were chosen because they take plain props.** The landing page stays a
  template with no view code. Components that need a list from the view
  (`accordion`, `tabs`, `table`) stay one `add` away.
- **The base template carries copies; the kit stays the source.** A component is
  edited only under `djangorocket/templates/ui/`. `make synccomponents`
  refreshes the copies, and the test suite fails on a stale one. Copies were
  preferred to rendering at `init` time because a project baked straight from
  the template with cookiecutter, which the docs and the end-to-end tests both
  do, has to get a working landing page too.
- **The page's own layout CSS reads the kit's custom properties**, with the same
  fallbacks, rather than using Tailwind utilities. The compiled stylesheet a
  project ships is committed, so new utilities would have meant rebuilding it,
  and a page themed by the same properties follows the kit when it is rethemed.
- **The landing page loads Geist from Google Fonts.** The kit is drawn in it and
  no component loads a font itself. It is three `<link>` lines in the page's
  `head` block, with a comment saying they can go.
- **`add` refuses a component that is already installed**, naming it and how to
  reinstall. With six pre-installed, that refusal is now an everyday message.

## What this rules out

- Editing a file under the base template's `components/ui/` by hand. Edit the
  kit and run `make synccomponents`.
- Shipping a component the landing page does not use. The list in
  `tools/sync_project_components.py` is what the page includes, and a test
  holds the two together.
- A landing page that needs context from its view, or a Tailwind rebuild, to
  render.
