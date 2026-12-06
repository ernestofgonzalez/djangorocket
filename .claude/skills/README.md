# Skills

Claude Code lists every directory here that holds a `SKILL.md`. Two kinds live
side by side, under two different licenses.

**This directory is deliberately flat.** Claude Code discovers a project skill
only at `.claude/skills/<skill-name>/SKILL.md`, exactly one level deep, and does
not scan deeper — so grouping the marketing skills into
`.claude/skills/marketing/` would un-list all thirty-nine of them with no error
to tell you. Renaming them to `marketing-<skill>` breaks the rule that a
skill's directory name match its frontmatter `name`. The grouping exists where
the files actually live, `.github/skills/marketing/seo/`; this directory is only
the surface Claude Code reads.

The supported way to scope skills to a subtree is a `.claude/skills/` of its
own inside that subtree (`docs/marketing/.claude/skills/<skill-name>/`), which
lists them namespaced but loads them only once the session reads or edits a
file under that directory. That trade was considered and declined: these should
be listed from startup, so an SEO request works without reading the runbooks
first.

## Vendored, MIT, not ours

The thirty-nine `seo-*`, `ai-*` and single-topic marketing skills are symlinks
into `.github/skills/marketing/seo/`, a modified copy of
[RomeoSEO/seo-skills](https://github.com/RomeoSEO/seo-skills) at upstream commit `e2fed0c` (2026-11-11), with the
vendor's branding removed.

**The MIT terms and the copyright holder are in
[`.github/skills/marketing/seo/LICENSE`](../../.github/skills/marketing/seo/LICENSE).**
It sits one level above what these symlinks point at, so it is not reachable
from this directory and no `SKILL.md` repeats it — the frontmatter says
`license: MIT` and nothing more. Two consequences worth knowing before you move
one:

- **Copy a skill somewhere else and the notice does not follow it.** MIT
  requires the copyright notice to travel with "all copies or substantial
  portions", so take that `LICENSE` along — zipping a skill for claude.ai,
  pasting one into another repo, or sending someone the directory.
- **Edit them as little as possible.** Every local change is a conflict on the
  next sync from upstream. Record the commit above whenever you re-sync.

## Ours, under the repo's license

`code-branch-review` is a real directory, written for this repo and covered by
the Apache License 2.0 in [`LICENSE.md`](../../LICENSE.md) like the rest of the
source. The MIT license above does not apply to it.

Neither set ships in the `djrocket` package: `.github/` is not a Python package
and is not in `MANIFEST.in`, so none of this reaches PyPI.
