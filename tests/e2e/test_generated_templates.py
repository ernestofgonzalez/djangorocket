"""Lint a freshly baked project's Django templates, as its own Makefile does.

``make linttemplates`` is one of the first targets a developer hits after
scaffolding, and it reported 47 findings out of the box until the shipped
templates were fixed -- 28 void elements left open, 15 unnamed
``{% endblock %}`` tags, a ``<button>`` that defaulted to submit, two
``<script type="text/javascript">``, and a ``base.html`` with no ``<title>``
at all. This drives
``tools/lint_templates.py``, which is exactly what this repo's own
``make linttemplates`` runs: bake a throwaway project, then run djlint over its
``src/`` with the ``[tool.djlint]`` the scaffold ships.

Only needs cookiecutter plus djlint, so it runs in the default ``pytest``
invocation. djlint is pinned in ``requirements/requirements-linting.txt``
rather than the testing requirements, so the test skips where it is absent --
including the CI test jobs, which install only the testing requirements.
"""

import importlib.metadata
import subprocess
import sys
from pathlib import Path

import pytest

from .conftest import REPO_ROOT, bake

LINT_TEMPLATES = REPO_ROOT / "tools" / "lint_templates.py"


@pytest.fixture(autouse=True)
def require_djlint():
    pytest.importorskip(
        "djlint", reason="djlint is pinned in requirements/requirements-linting.txt"
    )


@pytest.fixture(scope="module")
def project(tmp_path_factory):
    """Its own bake rather than the session fixture's.

    The e2e tests run ``collectstatic`` and ``compress`` inside the session
    project, which drop generated files under ``src/``; reading a project
    nothing else has touched keeps this independent of run order.
    """
    return bake(tmp_path_factory.mktemp("templates"))


def test_baked_templates_lint_clean():
    """``make linttemplates`` passes against a project straight out of the box."""
    result = subprocess.run(
        [sys.executable, str(LINT_TEMPLATES)],
        cwd=str(REPO_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    # The djlint version is part of the message because which rules exist is
    # part of the answer: a release older than the pin reports rules that have
    # since been retired upstream (H031) or fixed (H037 on ``data-client_id``).
    assert result.returncode == 0, "djlint {0}:\n{1}".format(
        importlib.metadata.version("djlint"), result.stdout
    )


def test_base_template_has_a_title(project):
    """The default ``<title>`` H016 asked for, which pages extend.

    Asserted separately from the lint run because it is the one finding whose
    fix changed how the templates work: pages used to set a title by overriding
    ``{% block head %}``, so the landing page -- which overrode it with nothing
    -- rendered no title at all.
    """
    base = Path(project, "src/templates/base.html").read_text(encoding="utf-8")
    assert "<title>{% block title %}My Project{% endblock title %}</title>" in base

    login = Path(
        project, "src/my_project/auth/templates/auth/pages/login.html"
    ).read_text(encoding="utf-8")
    assert "{% block title %}Login - {{ block.super }}{% endblock title %}" in login
