# docs

Two halves, side by side, with different audiences.

**Published documentation** — the Sphinx tree users read at
[djangorocket.com](https://djangorocket.com): `conf.py`, `index.rst`,
`development.rst`, `components.rst`, `initial-project-structure.rst`,
`changelog.rst`, and `_build/`. Everything here is reStructuredText, built with
`make -C docs html`, and published on every push to `main` by `.github/workflows/docs.yml`, which
builds it and force-pushes the result to the `gh-pages` branch.

**Internal documentation** — the Markdown directories below, which are not part
of the Sphinx build (`conf.py` excludes them) and are written for whoever, or
whatever, is working on the repo:

| Directory         | What it holds                                                                 |
| ----------------- | ----------------------------------------------------------------------------- |
| `decisions/`      | One file per product decision, so the same question is never asked twice.     |
| `agents/`         | The prompt each autonomous agent runs: coder, reviewer, designer, learning.   |
| `marketing/seo/`  | How organic-search work is decided, briefed, written, checked and published.  |

The split is by audience, not by format: a page that explains the project to
someone using `djangorocket` belongs in the `.rst` tree, and a page that
explains the project to someone changing it belongs here.
