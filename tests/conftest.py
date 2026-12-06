"""Global pytest configuration.

``tests/e2e`` holds two kinds of test. The ones marked ``e2e`` bake the
cookiecutter template into a real project, build a dedicated virtualenv and
install the generated project's dependencies; that takes minutes and needs a
compiler and libpq for ``psycopg2``, so they are opt-in behind ``--run-e2e``
(or ``make test-e2e``). The rest only render the template and inspect the
result, which is fast, so they run in the default ``pytest`` run alongside
``tests/django_tests``.

Selecting the slow ones therefore has to go by the marker. ``item.keywords``
also contains the names of the directories and files an item lives in, so
``"e2e" in item.keywords`` is true for everything under ``tests/e2e``
regardless of markers, and would skip the fast tests too.
"""

import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--run-e2e",
        action="store_true",
        default=False,
        help="Run the slow end-to-end tests that bake and boot a generated project.",
    )


def pytest_collection_modifyitems(config, items):
    if config.getoption("--run-e2e"):
        return

    skip_e2e = pytest.mark.skip(reason="need --run-e2e to run (slow; builds a venv)")
    for item in items:
        if item.get_closest_marker("e2e") is not None:
            item.add_marker(skip_e2e)
