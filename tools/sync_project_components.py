"""Copy the UI components a new project ships with into the base template.

A generated project's landing page is built from a handful of the kit's
components, so those have to be in the project the moment it is scaffolded --
``djangorocket add`` runs after ``init``, and a page that includes a template
which is not there yet is a 500. The base project template therefore carries a
copy of each one at ``src/templates/components/ui/<name>/<name>.html``, exactly
where ``add`` would have written it.

The copies are build output, not a second source. ``djangorocket/templates/ui``
stays the only place a component is edited; this script refreshes the copies
from it, and ``tests/e2e/test_project_components.py`` fails when one is stale.

    python tools/sync_project_components.py           # refresh the copies
    python tools/sync_project_components.py --check   # exit 1 if any is stale

A component's source is already wrapped in ``{% raw %}``, which is all the base
template needs too, so a copy is byte-for-byte the source and bakes to the same
file ``add`` renders.

Standard library only: it runs from ``make`` in a bare checkout.
"""

import argparse
import sys
from pathlib import Path

# tools/sync_project_components.py -> the checkout this script belongs to.
REPO_ROOT = Path(__file__).resolve().parents[1]

UI_TEMPLATES = REPO_ROOT / "djangorocket" / "templates" / "ui"

# The base project's templates directory. Cookiecutter placeholders stay
# literal: this is the template's source tree, not a baked project.
PROJECT_TEMPLATES = (
    REPO_ROOT
    / "djangorocket"
    / "templates"
    / "projects"
    / "base"
    / "{{ cookiecutter.project_dirname }}"
    / "src"
    / "templates"
)

# Mirrors COMPONENTS_SUBDIR in djangorocket/components.py: where ``add`` writes
# a component inside a project's templates directory.
COMPONENTS_SUBDIR = Path("components") / "ui"

# The components the landing page (src/templates/pages/index.html) includes.
# All six take plain props, so the page needs nothing from its view. Adding one
# here ships it with every new project: keep the list to what the page uses.
PROJECT_COMPONENTS = ("alert", "badge", "button", "card", "input", "switch")


def source_path(component):
    """The kit's own template for ``component``."""
    return (
        UI_TEMPLATES
        / component
        / "{{ cookiecutter.project_slug }}"
        / f"{component}.html"
    )


def shipped_path(component):
    """Where the base project template carries its copy of ``component``."""
    return PROJECT_TEMPLATES / COMPONENTS_SUBDIR / component / f"{component}.html"


def stale_components():
    """Names whose shipped copy is missing or differs from the kit's source."""
    stale = []
    for component in PROJECT_COMPONENTS:
        shipped = shipped_path(component)
        if (
            not shipped.is_file()
            or shipped.read_bytes() != source_path(component).read_bytes()
        ):
            stale.append(component)
    return stale


def unexpected_components():
    """Directories under the shipped ``components/ui/`` that are not listed.

    A component dropped from PROJECT_COMPONENTS would otherwise keep shipping,
    frozen at whatever the kit looked like the day it was removed.
    """
    shipped_root = PROJECT_TEMPLATES / COMPONENTS_SUBDIR
    if not shipped_root.is_dir():
        return []
    return sorted(
        entry.name
        for entry in shipped_root.iterdir()
        if entry.is_dir() and entry.name not in PROJECT_COMPONENTS
    )


def sync():
    """Refresh every shipped copy from the kit; return the names rewritten."""
    rewritten = stale_components()
    for component in rewritten:
        shipped = shipped_path(component)
        shipped.parent.mkdir(parents=True, exist_ok=True)
        shipped.write_bytes(source_path(component).read_bytes())
    return rewritten


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check",
        action="store_true",
        help="change nothing; exit 1 if a shipped copy is stale or unlisted",
    )
    args = parser.parse_args(argv)

    unexpected = unexpected_components()
    if unexpected:
        print(
            "Not in PROJECT_COMPONENTS, but shipped under components/ui/: "
            + ", ".join(unexpected)
            + ". Remove the directory or list the component.",
            file=sys.stderr,
        )

    if args.check:
        stale = stale_components()
        if stale:
            print(
                "Stale copies in the base project template: "
                + ", ".join(stale)
                + ". Run `make synccomponents`.",
                file=sys.stderr,
            )
        return 1 if stale or unexpected else 0

    for component in sync():
        print(f"Synced: {shipped_path(component).relative_to(REPO_ROOT)}")
    return 1 if unexpected else 0


if __name__ == "__main__":
    sys.exit(main())
