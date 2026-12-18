# docs

Two halves, side by side, with different audiences.

**Published documentation** — the Sphinx tree users read at
[djangorocket.com](https://djangorocket.com): `conf.py`, `index.rst`,
`getting-started.rst`, `development.rst`, `components.rst`,
`initial-project-structure.rst`, `changelog.rst`, and `_build/`. The pages are
reStructuredText, built with `make -C docs html`, and published on every push to
`main` by `.github/workflows/docs.yml`, which builds it and force-pushes the
result to the `gh-pages` branch.

The site's look lives beside the pages, in three directories Sphinx reads but
does not publish as pages:

| Directory     | What it holds                                                                                  |
| ------------- | ---------------------------------------------------------------------------------------------- |
| `_static/`    | `css/rocket.css` (the theme, over Furo), `css/landing.css` and `js/preflight.js` (the home page), the fonts and the favicon. |
| `_templates/` | `landing.html` (the home page), `page.html` (the footer), `sidebar/brand.html`, and under `rocket/` the mascot and the macro that draws every sprite from rows of text. |
| `_ext/`       | `rocket_pygments.py`, the syntax colours for code samples.                                     |

Colours, type and the size of an interface pixel are custom properties at the
top of `rocket.css`; change them there and every page follows. The drawings
(rocket, brand mark, icons) are pixel art written as text in the templates: to
change one, edit its rows. The home page is a template, not a
page of prose: `index.rst` holds only the sidebar's toctrees and asks for
`landing.html` with a `:template:` field. Why the site looks the way it does is
in `decisions/2026-12-18-docs-site-has-its-own-playful-look.md`.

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
