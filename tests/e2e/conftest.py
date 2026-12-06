"""Fixtures and helpers for the end-to-end tests.

These exercise the real product journey: run the scaffolder -> get a Django
project -> prove that project actually boots. Because the generated project pins
heavy dependencies (``psycopg2``, ``boto3``, ``opensearch-py`` ...) we build a
dedicated virtualenv once per test session and reuse it across the e2e tests.
"""

import importlib.util
import os
import shutil
import subprocess
import sys
from collections import namedtuple
from pathlib import Path

import pytest
from cookiecutter.main import cookiecutter

# tests/e2e/conftest.py -> repo root is two levels up.
REPO_ROOT = Path(__file__).resolve().parents[2]
BASE_TEMPLATE = REPO_ROOT / "djangorocket" / "templates" / "projects" / "base"
UI_TEMPLATES = REPO_ROOT / "djangorocket" / "templates" / "ui"
ZIP_TOOL = REPO_ROOT / "tools" / "zip_templates.py"

# Where `add` writes a component inside a project's templates directory;
# mirrors COMPONENTS_SUBDIR in djangorocket/components.py.
COMPONENTS_SUBDIR = Path("components") / "ui"

# Every component the UI kit ships. Listed by hand on purpose: a template
# directory that goes missing, or one added without a sample render in
# ``test_ui_components.py``, fails the suite instead of passing unnoticed.
UI_COMPONENTS = (
    "accordion",
    "alert",
    "avatar",
    "badge",
    "breadcrumb",
    "button",
    "card",
    "checkbox",
    "dialog",
    "dropdown-menu",
    "input",
    "pagination",
    "radio-group",
    "select",
    "switch",
    "table",
    "tabs",
    "textarea",
    "toast",
    "tooltip",
)

# Minimal environment needed to import the generated ``settings.py`` and run
# ``manage.py`` against a fresh scaffold. Several of these are *mandatory*:
# settings.py reads them at import time and crashes when they are missing
# (e.g. ``json.loads(os.environ["ALLOWED_HOSTS"])``), and the OpenSearch signer
# raises "Credentials cannot be empty" unless AWS_* are set. DATABASE_URL points
# at SQLite via dj-database-url so the tests need no running Postgres.
GENERATED_PROJECT_ENV = {
    "SECRET_KEY": "e2e-insecure-test-key",
    "DEBUG": "False",
    "ALLOWED_HOSTS": '["*"]',
    "CORS_ALLOWED_ORIGINS": "[]",
    "INTERNAL_IPS": "[]",
    "DATABASE_URL": "sqlite:///e2e.sqlite3",
    "SECURE_SSL_REDIRECT": "False",
    "AWS_ACCESS_KEY_ID": "testing",
    "AWS_SECRET_ACCESS_KEY": "testing",
    "AWS_OPEN_SEARCH_REGION_NAME": "us-east-1",
}

VenvProject = namedtuple("VenvProject", ["python", "project_dir", "env"])


def run(cmd, cwd, env=None, check=True):
    """Run a command, capturing combined output, and (optionally) assert success."""
    result = subprocess.run(
        [str(part) for part in cmd],
        cwd=str(cwd),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    if check and result.returncode != 0:
        raise AssertionError(
            "command failed with exit code "
            f"{result.returncode}: {' '.join(str(part) for part in cmd)}\n\n"
            f"{result.stdout}"
        )
    return result


def bake(output_dir, extra_context=None):
    """Bake the base project template into ``output_dir``; return the project path."""
    project_dir = cookiecutter(
        str(BASE_TEMPLATE),
        no_input=True,
        output_dir=str(output_dir),
        extra_context=extra_context or {},
    )
    return Path(project_dir)


@pytest.fixture(scope="session")
def baked_project(tmp_path_factory):
    """A project baked once from the base template for the whole session."""
    output_dir = tmp_path_factory.mktemp("baked")
    return bake(output_dir)


# The Python range a generated project supports: its ``runtime.txt`` floor up to
# the newest release its pins handle. Newest first -- see ``_builder_python``.
SUPPORTED_PYTHONS = ("3.14", "3.13", "3.12", "3.11", "3.10")


def _builder_python():
    """Pick an interpreter to install the generated project's deps into.

    ``make bootstrap`` builds the project's virtualenv with a bare
    ``python3 -m venv``, so a generated project runs on whatever interpreter the
    developer happens to have -- in practice the newest one installed. This
    prefers the newest supported interpreter on PATH for the same reason.

    It used to prefer the *oldest* (3.10/3.11), which hid a breakage for an
    entire Python release: Python 3.14 changed ``copy.copy(super())``, so
    Django 5.0's ``BaseContext.__copy__`` raised ``AttributeError: 'super'
    object has no attribute 'dicts'`` and every page that renders an inclusion
    tag -- the landing page included -- returned a 500, while this suite stayed
    green on 3.10.

    ``DJANGOROCKET_E2E_PYTHON`` overrides the choice, which is how CI pins each
    end of the supported range to its matrix job (an interpreter name to look up
    on PATH, or a full path). Returns ``None`` if nothing suitable is available
    (the fixtures then skip).

    Note: ``requirements.txt`` pins the source ``psycopg2`` (no wheels), so the
    chosen interpreter's environment must have ``pg_config`` (libpq) on PATH to
    build it. The ``psycopg2==2.9.10`` pin itself builds fine on modern CPython.
    """
    override = os.environ.get("DJANGOROCKET_E2E_PYTHON")
    if override:
        return shutil.which(override) or override
    for version in SUPPORTED_PYTHONS:
        found = shutil.which("python{0}".format(version))
        if found:
            return found
    if sys.version_info >= (3, 10):
        return sys.executable
    return None


@pytest.fixture(scope="session")
def project_venv(baked_project, tmp_path_factory):
    """A virtualenv with the generated project's requirements installed.

    Built once per session (installing ~40 packages, incl. compiling psycopg2).
    """
    builder = _builder_python()
    if builder is None:
        pytest.skip(
            "e2e needs a Python {0} interpreter to build the generated "
            "project's virtualenv (none found on PATH).".format(
                "/".join(reversed(SUPPORTED_PYTHONS))
            )
        )

    venv_dir = tmp_path_factory.mktemp("venv")
    subprocess.run([builder, "-m", "venv", str(venv_dir)], check=True)

    bin_dir = venv_dir / ("Scripts" if os.name == "nt" else "bin")
    python = bin_dir / "python"

    run(
        [python, "-m", "pip", "install", "--upgrade", "pip", "wheel"], cwd=baked_project
    )
    for req in ("requirements.txt", "requirements-testing.txt"):
        run(
            [
                python,
                "-m",
                "pip",
                "install",
                "-r",
                baked_project / "requirements" / req,
            ],
            cwd=baked_project,
        )

    env = {**os.environ, **GENERATED_PROJECT_ENV}
    env.pop("PYTHONPATH", None)  # don't leak the outer env into the inner venv
    return VenvProject(python=python, project_dir=baked_project, env=env)


def djangorocket_cli():
    """Locate the installed ``djangorocket`` console script."""
    found = shutil.which("djangorocket")
    if found:
        return found
    # Console scripts are installed alongside the interpreter running the tests.
    candidate = Path(sys.executable).parent / "djangorocket"
    return str(candidate) if candidate.exists() else None


def run_add(*args, cwd):
    """Run ``djangorocket add ...`` via the real console script.

    Stdin is empty on purpose: ``add`` must not ask anything, so any prompt it
    grows back hits EOF and fails the calling test instead of passing on a
    default that was never typed. Stderr is folded into stdout because a failure
    is reported there (``click`` writes a ``ClickException`` to stderr), and
    tests assert on the message as well as the exit code.
    """
    cli = djangorocket_cli()
    if cli is None:
        pytest.skip("djangorocket console script not found")
    return subprocess.run(
        [cli, "add", *args],
        cwd=str(cwd),
        input="",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )


@pytest.fixture(scope="session")
def ui_zips():
    """Regenerate every packaged UI template zip from source via the project tool.

    ``add`` loads these zips through ``importlib.resources``; they are gitignored
    build artifacts that ``setup.py`` rebuilds on install. Regenerating them here
    keeps the tests hermetic and also exercises the packaging tool end to end.
    Every template is zipped, not just the one under test, so ``add``'s component
    lookup sees the same set a real install ships.
    """
    spec = importlib.util.spec_from_file_location("zip_templates", ZIP_TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    zips = {}
    for template in sorted(p for p in UI_TEMPLATES.iterdir() if p.is_dir()):
        if not (template / "cookiecutter.json").is_file():
            continue
        module.zip_template(str(template))
        zip_path = template.with_suffix(".zip")
        assert zip_path.is_file()
        zips[template.name] = zip_path

    # Every shipped component must be there, or a passing suite means nothing.
    assert set(UI_COMPONENTS) <= set(zips), sorted(zips)
    return zips
