"""Prove the generated project's pinned docs requirements can actually run.

Opt-in (``--run-e2e``). The project's root ``requirements.txt`` pulls in
``requirements/requirements-docs.txt``, so ``make bootstrap`` installs whatever
is pinned there -- and a pin can install perfectly while being unimportable on
every interpreter the project supports. That is exactly what happened: sphinx
3.5.3 shipped a pure-Python wheel that installs anywhere, then raised
``ImportError: cannot import name 'Union' from 'types'`` the moment it was
imported, because ``sphinx/util/typing.py`` reaches for ``types.Union`` under
an ``if sys.version_info > (3, 10)`` guard. A project's whole supported range
is 3.10 and up, so there was no interpreter on which its docs could be built.

Nothing caught it because the shared ``project_venv`` installs
``requirements/requirements.txt`` and ``requirements/requirements-testing.txt``
directly, never the root file ``make bootstrap`` uses -- so the docs pin was
never installed by any test. This builds a throwaway venv from that one file
and runs the command it exists to provide.
"""

import os
import subprocess

import pytest

from .conftest import _builder_python, run

pytestmark = pytest.mark.e2e

CONF_PY = 'project = "Docs smoke test"\nextensions = []\n'
INDEX_RST = "Docs smoke test\n===============\n\nA page to build.\n"


@pytest.fixture(scope="module")
def docs_venv(baked_project, tmp_path_factory):
    """A venv with only ``requirements/requirements-docs.txt`` installed."""
    builder = _builder_python()
    if builder is None:
        pytest.skip("no supported interpreter on PATH to build a venv with")

    venv_dir = tmp_path_factory.mktemp("docs-venv")
    subprocess.run([builder, "-m", "venv", str(venv_dir)], check=True)
    bin_dir = venv_dir / ("Scripts" if os.name == "nt" else "bin")

    run([bin_dir / "python", "-m", "pip", "install", "--upgrade", "pip"], cwd=venv_dir)
    run(
        [
            bin_dir / "python",
            "-m",
            "pip",
            "install",
            "-r",
            baked_project / "requirements" / "requirements-docs.txt",
        ],
        cwd=venv_dir,
    )
    return bin_dir


def test_sphinx_is_importable(docs_venv):
    """The regression guard proper: the pin runs, rather than merely installing."""
    result = run([docs_venv / "sphinx-build", "--version"], cwd=docs_venv, check=False)
    assert result.returncode == 0, result.stdout


def test_sphinx_builds_html(docs_venv, tmp_path):
    """And it gets all the way through a build, not just an import."""
    source = tmp_path / "docs"
    source.mkdir()
    (source / "conf.py").write_text(CONF_PY, encoding="utf-8")
    (source / "index.rst").write_text(INDEX_RST, encoding="utf-8")
    out = tmp_path / "_build"

    result = run(
        [docs_venv / "sphinx-build", "-b", "html", source, out],
        cwd=tmp_path,
        check=False,
    )
    assert result.returncode == 0, result.stdout
    assert (out / "index.html").is_file()
