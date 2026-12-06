"""Lint the shipped Django templates the way a generated project does.

Backs ``make linttemplates``. It bakes the base template into a throwaway
directory and runs djlint over *that*, rather than over the Cookiecutter
sources in ``djangorocket/templates/``.

The sources cannot usefully be linted directly. They interpolate the project
slug by leaving the ``{% raw %}`` block mid-tag::

    <a href="{% url '{%- endraw -%}{{ cookiecutter.project_slug }}{%- raw -%}-auth:login' %}"

djlint's HTML parser reads that as a malformed attribute and invents findings
from it -- a different set in every release. Over these same files, djlint
1.19.7 reports 20 T027 ("unclosed string"); 1.46.4 reports 16 H025 and 6 H054
("orphan tag", "nested interactive element") on the very same lines. What the
line bakes into, ``<a href="{% url 'my_project-auth:login' %}">``, is ordinary
Django HTML with nothing wrong with it. Suppressing whichever rules the current
release trips over would mean rechecking that list on every upgrade, and
switching off rules worth having in a real template.

So this runs the check where it means something: the same djlint invocation a
generated project's own ``make linttemplates`` runs, over the same files, with
the ``[tool.djlint]`` the scaffold ships. ``make formattemplates`` still works
on the sources -- that is where an edit has to land, and the formatter keeps
each splice on a single line, which is what Django's tokenizer needs.

This mirrors how ``.flake8``, ``.isort.cfg`` and ``pyproject.toml`` already
exclude the same directory from this repo's Python linters, for the same
reason: a Cookiecutter source is not yet the language it is a template for.

Kept to the standard library plus the checkout's own dependencies -- it runs
from the repo's development environment, which has ``cookiecutter``.
"""

import argparse
import os
import subprocess
import sys
import tempfile

from cookiecutter.main import cookiecutter

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_TEMPLATE = os.path.join(REPO_ROOT, "djangorocket", "templates", "projects", "base")


def bake(output_dir):
    """Bake the base project template into ``output_dir``; return its path."""
    return cookiecutter(
        BASE_TEMPLATE, no_input=True, output_dir=output_dir, extra_context={}
    )


def lint(project_dir, reformat=False):
    """Run the generated project's own djlint check inside ``project_dir``.

    Invoked exactly as the generated ``Makefile`` does -- ``src/`` relative to
    the project root -- because djlint resolves its configuration by walking up
    from the path it is given, and that is what makes it read the project's
    ``pyproject.toml`` rather than this repo's.
    """
    command = [sys.executable, "-m", "djlint", "src/", "--extension=html"]
    command.append("--reformat" if reformat else "--lint")
    return subprocess.run(command, cwd=project_dir).returncode


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--keep",
        metavar="DIR",
        help=(
            "Bake into DIR and leave it behind, instead of a temporary "
            "directory that is deleted on exit. Useful for inspecting a "
            "finding against the rendered file it was reported on."
        ),
    )
    args = parser.parse_args(argv)

    if args.keep:
        os.makedirs(args.keep, exist_ok=True)
        return lint(bake(args.keep))

    with tempfile.TemporaryDirectory(prefix="djangorocket-djlint-") as output_dir:
        return lint(bake(output_dir))


if __name__ == "__main__":
    sys.exit(main())
