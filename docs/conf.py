# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys

# The site's Pygments styles live beside the docs (see _ext/rocket_pygments.py).
sys.path.insert(0, os.path.abspath("_ext"))

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "Django Rocket"
copyright = "2023-2026, Ernesto F. González"
author = "Ernesto F. González"
release = "1.0.0a2"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ["sphinx_copybutton", "sphinx_issues"]

templates_path = ["_templates"]
# The internal engineering docs (docs/README.md, decisions/, agents/, marketing/)
# are Markdown written for whoever changes this repo, not for its users, and are
# no part of the published tree. See docs/README.md.
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "README.md",
    "agents",
    "decisions",
    "marketing",
]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

# Furo does the structural work (sidebar, search, the light/dark switch, the
# mobile drawers). The look is ours: _static/css/rocket.css reskins it, and the
# templates under _templates/ replace the brand, the footer and the home page.
html_theme = "furo"
# Sphinx's default, "Django Rocket 1.0.0a2 documentation", put a version in
# every browser tab and search result. The version is in the sidebar instead.
html_title = "Django Rocket"
html_static_path = ["_static"]
html_css_files = ["css/rocket.css"]
html_favicon = "_static/img/favicon.svg"

pygments_style = "rocket_pygments.RocketLight"
pygments_dark_style = "rocket_pygments.RocketDark"

# Shell prompts are not part of the command: leave them out of what the copy
# button puts on the clipboard.
copybutton_exclude = ".linenos, .gp"

# -- Linking Github issues --------------------------------------------------
# https://github.com/sloria/sphinx-issues

issues_github_path = "ErnestoFGonzalez/djangorocket"

# Links the templates under _templates/ point at.
html_context = {
    "repository_url": f"https://github.com/{issues_github_path}",
    "pypi_url": "https://pypi.org/project/djrocket/",
}


# -- Per-page templates ------------------------------------------------------


def _use_page_template(app, pagename, templatename, context, doctree):
    """Render a page with the template its ``:template:`` field names.

    A page opts in with a field at the very top of its source, as
    ``index.rst`` does for the home page::

        :template: landing.html

    Sphinx swaps in whatever template name this handler returns; ``None``
    leaves the page on the theme's default.
    """
    return (context.get("meta") or {}).get("template")


def setup(app):
    app.connect("html-page-context", _use_page_template)
