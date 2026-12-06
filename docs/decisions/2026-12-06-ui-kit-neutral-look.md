# The UI kit has one neutral look, light and dark

**Date:** 2026-12-06
**Who:** the person who commissioned the kit, asked directly which look to ship
**Design:** https://claude.ai/artifact/PBQ9iZHk4KvmUHJKPEDT4J

## Context

`accordion` and `button` shipped first, drawn against a red-accent, square-cornered
look set in Archivo. The design for the full kit of twenty components uses a
different one: neutral greys, a neutral primary, 8px corners, 1px rules, Geist
and Geist Mono, with a dark counterpart. Shipping eighteen new components in the
new look beside two in the old one would have given a generated project two
visual languages until it defined every custom property itself.

## Decision

Every component under `djangorocket/templates/ui/` uses the neutral look.
`accordion` and `button` were restyled to match; their props, markup and
behaviour were kept.

- Components read shared design-system custom properties, each with a fallback:
  `--color-text`, `--color-text-muted`, `--color-bg`, `--color-surface`,
  `--color-muted`, `--color-secondary`, `--color-divider`, `--color-input`,
  `--color-primary`, `--color-primary-contrast`, `--color-success`,
  `--color-danger`, `--color-danger-solid`, `--color-ring`, `--shadow-lg`,
  `--font-body`, `--font-mono`, `--radius-md`.
- Light is the default fallback. The dark fallbacks apply under an ancestor
  carrying `.dark` or `data-theme="dark"`. A property the page defines wins in
  both.
- Primary is neutral. Color carries meaning only: success, danger. It is never
  the only signal: every state it marks also has an icon, a shape or text.

## What this rules out

- A component that hard-codes a color, a font or a radius instead of reading
  the shared properties.
- A new component drawn in its own look. A design for this kit joins the set.
- Reading `--color-accent`, `--font-heading` or `--space-*`, which the first two
  components used and no component reads any more.
