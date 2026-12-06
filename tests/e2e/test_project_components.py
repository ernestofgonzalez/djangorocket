"""The UI components a new project ships with, and the landing page built on them.

A generated project's landing page includes six components of the UI kit, so
the base project template carries a copy of each (see
``tools/sync_project_components.py``). Two things can go wrong without anything
else in the scaffold changing, and both end in a 500 on the first page a new
user opens:

* a copy drifts from the kit, or the page includes a component nobody shipped;
* the page itself stops rendering.

``test_landing_page.py`` renders the page in a booted project, but only behind
``--run-e2e``. These tests bake the template and render it with Django's
template engine alone, so they run in the default ``pytest`` invocation.
"""

import importlib.util
import re
import types

import pytest

from .conftest import COMPONENTS_SUBDIR, REPO_ROOT, UI_COMPONENTS, bake, run_add

django = pytest.importorskip("django")

from django.template import Context, Engine  # noqa: E402
from django.urls import include, path, set_urlconf  # noqa: E402

SYNC_TOOL = REPO_ROOT / "tools" / "sync_project_components.py"

# Where the landing page sends a reader for the rest. The anchors are sections
# of docs/components.rst; ``test_docs_have_the_sections_the_landing_page_links``
# keeps the two in step.
COMPONENT_DOCS = "https://djangorocket.com/components.html"

# The root class each shipped component renders, which is how the tests tell a
# component that rendered from one that was merely mentioned.
ROOT_CLASSES = {
    "alert": "dr-alert",
    "badge": "dr-badge",
    "button": "dr-btn",
    "card": "dr-card",
    "input": "dr-input",
    "switch": "dr-switch",
}

INCLUDE = re.compile(r'{% include "components/ui/([a-z-]+)/([a-z-]+)\.html"')

# The page prints one include as an example, inside ``{% verbatim %}``; it is
# text, not an include the page performs.
VERBATIM = re.compile(r"{% verbatim %}.*?{% endverbatim %}", re.DOTALL)


def _load_sync_tool():
    spec = importlib.util.spec_from_file_location("sync_project_components", SYNC_TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync_tool = _load_sync_tool()
PROJECT_COMPONENTS = sync_tool.PROJECT_COMPONENTS


@pytest.fixture(scope="module", autouse=True)
def _django_settings():
    """The bare minimum to render a template outside a project.

    Shared with ``test_ui_components.py``: whichever module runs first
    configures settings, with the same values.
    """
    from django.conf import settings

    if not settings.configured:
        settings.configure(USE_THOUSAND_SEPARATOR=True)
        django.setup()


@pytest.fixture(scope="module")
def templates_dir(baked_project):
    return baked_project / "src" / "templates"


@pytest.fixture(scope="module")
def landing_source(templates_dir):
    return (templates_dir / "pages" / "index.html").read_text(encoding="utf-8")


def test_shipped_components_are_part_of_the_kit():
    assert set(PROJECT_COMPONENTS) <= set(UI_COMPONENTS)
    assert set(PROJECT_COMPONENTS) == set(ROOT_CLASSES)


def test_shipped_copies_match_the_kit():
    """The base template's copies are build output of ``make synccomponents``.

    A component edited in ``djangorocket/templates/ui`` and not re-synced would
    leave new projects on the old version while ``add`` installs the new one.
    """
    assert sync_tool.stale_components() == [], "run `make synccomponents`"
    assert sync_tool.unexpected_components() == []


@pytest.mark.parametrize("component", PROJECT_COMPONENTS)
def test_baked_project_ships_what_add_would_install(
    templates_dir, tmp_path, ui_zips, component
):
    """A shipped component is byte-for-byte the file ``add`` renders.

    So a project that got ``button`` from ``init`` and one that got it from
    ``djangorocket add button`` hold the same template, and the component docs
    describe both.
    """
    shipped = templates_dir / COMPONENTS_SUBDIR / component / f"{component}.html"
    assert shipped.is_file()

    result = run_add(component, "--templates-dir", str(tmp_path), cwd=tmp_path)
    assert result.returncode == 0, result.stdout
    added = tmp_path / COMPONENTS_SUBDIR / component / f"{component}.html"

    assert shipped.read_bytes() == added.read_bytes()


def test_landing_page_includes_exactly_the_shipped_components(landing_source):
    """Every include resolves to a shipped file, and nothing ships unused."""
    included = set()
    for directory, filename in INCLUDE.findall(VERBATIM.sub("", landing_source)):
        assert directory == filename, f"{directory}/{filename}.html"
        included.add(directory)

    assert included == set(PROJECT_COMPONENTS)


def test_add_refuses_a_shipped_component_in_a_new_project(baked_project, ui_zips):
    """``add button`` in a fresh project keeps the project's copy and says so."""
    shipped = (
        baked_project / "src" / "templates" / COMPONENTS_SUBDIR / "button"
    ) / "button.html"
    before = shipped.read_bytes()

    result = run_add("button", cwd=baked_project)

    assert result.returncode != 0, result.stdout
    assert "'button' is already installed" in result.stdout, result.stdout
    assert shipped.read_bytes() == before


# -- rendering the page ------------------------------------------------------
#
# ``pages/index.html`` extends the project's ``base.html``, which loads
# django-compressor and django-tailwind -- neither is installed here. A stub
# ``base.html`` with the same two blocks stands in for it, found first on the
# template path, so the page and every component it includes are the real ones.

STUB_BASE = """<!DOCTYPE html>
<html lang="en">
    <head>
        <title>{% block title %}My Project{% endblock title %}</title>
        {% block head %}{% endblock head %}
    </head>
    <body>{% block body %}{% endblock body %}</body>
</html>
"""


def _view(request):  # pragma: no cover - only reversed, never called
    raise AssertionError("the landing page tests never dispatch a request")


def _urlconf():
    """The three routes the page reverses, named as a baked project names them."""
    auth = types.ModuleType("landing_test_auth_urls")
    auth.app_name = "my_project-auth"
    auth.urlpatterns = [
        path("login/", _view, name="login"),
        path("register/", _view, name="register"),
        path("settings/account/", _view, name="account-settings"),
    ]
    root = types.ModuleType("landing_test_urls")
    root.urlpatterns = [path("", _view, name="index"), path("", include(auth))]
    return root


@pytest.fixture(scope="module")
def engine(templates_dir, tmp_path_factory):
    stub_dir = tmp_path_factory.mktemp("stub-base")
    (stub_dir / "base.html").write_text(STUB_BASE, encoding="utf-8")
    return Engine(dirs=[str(stub_dir), str(templates_dir)])


@pytest.fixture
def render(engine):
    set_urlconf(_urlconf())
    try:
        template = engine.get_template("pages/index.html")
        yield lambda context=None: template.render(Context(context or {}))
    finally:
        set_urlconf(None)


class _Request:
    """As much of a request as the page reads: who is looking at it."""

    def __init__(self, authenticated):
        self.user = types.SimpleNamespace(is_authenticated=authenticated)


def test_landing_page_renders_every_shipped_component(render):
    html = render()

    assert "Your project is live." in html
    assert "<title>My Project</title>" in html
    for component, root_class in ROOT_CLASSES.items():
        assert f'class="{root_class}' in html, component
    # Nothing left unrendered: no template syntax in the page a browser gets,
    # other than the include example it prints on purpose.
    example = '{% include "components/ui/toast/toast.html" with messages=messages %}'
    assert html.count("{%") == 1 and example in html


def test_landing_page_writes_each_components_assets_once(render):
    """``omit_assets=True`` on every include after the first.

    Six components carry a ``<style>`` block each, and the page has one of its
    own. A seventh include that forgot the flag would repeat a component's
    styles -- and, for button, its icon sprite and script.
    """
    html = render()

    assert html.count("<style>") == len(PROJECT_COMPONENTS) + 1
    assert html.count('class="dr-btn-sprite"') == 1
    assert html.count("window.__drButtonReady = true") == 1


def test_landing_page_points_at_the_component_docs(render):
    html = render()

    assert f'href="{COMPONENT_DOCS}"' in html
    assert f'href="{COMPONENT_DOCS}#wrapping-content-in-a-card"' in html
    assert "djangorocket add dialog table toast" in html
    # The fourteen components that are one `add` away are all named.
    for component in set(UI_COMPONENTS) - set(PROJECT_COMPONENTS):
        assert component in html, component


def test_docs_have_the_sections_the_landing_page_links(landing_source):
    """An anchor the page links to is a section the docs actually have.

    Sphinx derives a section's anchor from its title, so the titles are what
    has to stay put.
    """
    components_doc = (REPO_ROOT / "docs" / "components.rst").read_text(encoding="utf-8")
    development_doc = (REPO_ROOT / "docs" / "development.rst").read_text(
        encoding="utf-8"
    )

    assert "components.html#wrapping-content-in-a-card" in landing_source
    assert "\nWrapping content in a card\n" in components_doc
    assert "development.html#set-up-stripe" in landing_source
    assert "\nSet up Stripe\n" in development_doc


def test_landing_page_offers_sign_in_to_a_visitor(render):
    html = render({"request": _Request(authenticated=False)})

    assert 'href="/login/"' in html
    assert 'href="/register/"' in html
    assert 'href="/settings/account/"' not in html


def test_landing_page_offers_settings_to_a_signed_in_user(render):
    html = render({"request": _Request(authenticated=True)})

    assert 'href="/settings/account/"' in html
    assert 'href="/login/"' not in html
    assert 'href="/register/"' not in html
    # The button's styles still arrive exactly once on this branch.
    assert html.count('class="dr-btn-sprite"') == 1


def test_landing_page_escapes_the_project_name(tmp_path):
    """A project name is printed into HTML, so it is escaped when baked."""
    project = bake(
        tmp_path,
        extra_context={
            "project_name": "Salt & Pepper",
            "project_slug": "salt_pepper",
            "project_dirname": "salt-pepper",
        },
    )
    templates = project / "src" / "templates"
    base = (templates / "base.html").read_text(encoding="utf-8")
    landing = (templates / "pages" / "index.html").read_text(encoding="utf-8")

    # base.html holds the default title every page inherits; the landing page
    # prints the name again in its brand link.
    assert (
        "<title>{% block title %}Salt &amp; Pepper{% endblock title %}</title>" in base
    )
    assert ">Salt &amp; Pepper</a>" in landing
    for source in (base, landing):
        assert "Salt & Pepper" not in source
