# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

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

html_theme = "furo"
html_static_path = ["_static"]

# -- Linking Github issues --------------------------------------------------
# https://github.com/sloria/sphinx-issues

issues_github_path = "ErnestoFGonzalez/djangorocket"
