"""Tests for the UI kit: every component ``djangorocket add`` can install.

``test_add_command.py`` covers the command itself against two components. This
module covers the kit: each of the components is installed through the real CLI
and then rendered by Django's template engine with a realistic context, which is
the only way to find out that a template has a syntax error, reads a prop under
the wrong name, or documents an include path it cannot be included at.

Like ``test_add_command.py`` these only render templates, so they run in the
default ``pytest`` invocation rather than behind ``--run-e2e``.
"""

import json

import pytest

from .conftest import COMPONENTS_SUBDIR, UI_COMPONENTS, UI_TEMPLATES, run_add

django = pytest.importorskip("django")

from django.core.paginator import Paginator  # noqa: E402
from django.template import Context, Engine  # noqa: E402
from django.utils.safestring import mark_safe  # noqa: E402


class _Message:
    """Stands in for ``django.contrib.messages`` storage entries."""

    def __init__(self, message, level_tag):
        self.message = message
        self.level_tag = level_tag

    def __str__(self):
        return self.message


def _page(number, per_page=10, total=195):
    return Paginator(range(total), per_page).page(number)


# One realistic context per component, and markup the render must contain.
SAMPLES = {
    "accordion": {
        "context": {
            "title": "Questions",
            "items": [
                {"title": "What's included?", "body": "Auth, billing and an API."},
                {
                    "title": "How do I add a component?",
                    "body": "Run the add command.",
                    "id": "add",
                },
                {
                    "title": "Single sign-on",
                    "meta": "Team plan only",
                    "body": "",
                    "disabled": True,
                },
            ],
        },
        "expects": [
            "dr-accordion",
            'aria-expanded="true"',
            'id="add"',
            "Team plan only",
        ],
    },
    "alert": {
        "context": {
            "title": "Payment failed",
            "description": "We couldn't charge your card.",
            "variant": "destructive",
            "action_label": "Update card",
            "action_href": "/billing/",
        },
        "expects": [
            "dr-alert--destructive",
            'role="alert"',
            'href="/billing/"',
            "Update card",
        ],
    },
    "avatar": {
        "context": {"name": "Ada King", "status": "online"},
        "expects": [
            "dr-avatar--md",
            'aria-label="Ada King"',
            ">AD<",
            "dr-avatar__status--online",
        ],
    },
    "badge": {
        "context": {"label": "Active", "variant": "outline", "dot": "success"},
        "expects": ["dr-badge--outline", "dr-badge__dot--success", "Active"],
    },
    "breadcrumb": {
        "context": {
            "items": [
                {"label": "Settings", "href": "/settings/"},
                {"ellipsis": True},
                {"label": "Billing", "href": "/settings/billing/"},
                {"label": "Invoices", "href": "/settings/billing/invoices/"},
            ]
        },
        "expects": [
            'aria-label="Breadcrumb"',
            'href="/settings/billing/"',
            '<span class="dr-breadcrumb__page" aria-current="page">Invoices</span>',
            "dr-breadcrumb__ellipsis",
        ],
    },
    "button": {
        "context": {
            "label": "Cancel subscription",
            "variant": "destructive",
            "icon": "check",
        },
        "expects": ["dr-btn--destructive", "#dr-btn-i-check", "Cancel subscription"],
    },
    "card": {
        "context": {
            "title": "Pro plan",
            "description": "Renews on 1 March.",
            "body": "Stripe subscriptions and webhooks.",
            "footer": mark_safe('<a href="/billing/">Manage billing</a>'),
        },
        "expects": [
            '<h3 class="dr-card__title">Pro plan</h3>',
            "dr-card__body",
            '<a href="/billing/">Manage billing</a>',
        ],
    },
    "checkbox": {
        "context": {
            "name": "terms",
            "label": "Accept terms and conditions",
            "description": "You agree to the Terms of Service.",
            "checked": True,
        },
        "expects": [
            'type="checkbox"',
            'id="id_terms"',
            'for="id_terms"',
            "checked",
            'aria-describedby="id_terms-description"',
        ],
    },
    "dialog": {
        "context": {
            "dialog_id": "cancel-plan",
            "title": "Cancel subscription?",
            "description": "Your plan stays active until the end of the period.",
            "confirm_label": "Cancel subscription",
            "confirm_variant": "destructive",
            "cancel_label": "Keep plan",
            "form_action": "/billing/cancel/",
        },
        "expects": [
            '<dialog class="dr-dialog"',
            'id="cancel-plan"',
            'aria-labelledby="cancel-plan-title"',
            'method="post" action="/billing/cancel/"',
            'name="csrfmiddlewaretoken"',
            "dr-dialog__button--destructive",
            "Keep plan",
        ],
    },
    "dropdown-menu": {
        "context": {
            "label": "My account",
            "heading": "you@example.com",
            "items": [
                {"label": "Account", "href": "/account/", "shortcut": "⌘A"},
                {"label": "Team", "disabled": True},
                {"separator": True},
                {"label": "Log out", "action": "/logout/", "destructive": True},
            ],
        },
        "expects": [
            'aria-haspopup="menu"',
            'aria-expanded="false"',
            'href="/account/"',
            'aria-disabled="true"',
            'action="/logout/"',
            'name="csrfmiddlewaretoken"',
            "dr-dropdown-menu__item--destructive",
        ],
    },
    "input": {
        "context": {
            "name": "email",
            "label": "Email",
            "type": "email",
            "value": "ada@example.com",
            "help_text": "Used for login and receipts.",
            "error": "Enter a valid email address.",
            "required": True,
        },
        "expects": [
            'type="email"',
            'name="email"',
            'value="ada@example.com"',
            'aria-invalid="true"',
            'aria-describedby="id_email-error id_email-help"',
            "dr-input--invalid",
            "required",
        ],
    },
    "pagination": {
        "context": {"page_obj": _page(7), "query": "q=stripe&"},
        "expects": [
            'aria-label="Pagination"',
            'href="?q=stripe&amp;page=6"',
            'aria-current="page">7</a>',
            'rel="next"',
            "dr-pagination__ellipsis",
        ],
    },
    "radio-group": {
        "context": {
            "name": "interval",
            "legend": "Billing interval",
            "value": "yearly",
            "options": [
                {"value": "monthly", "label": "Monthly"},
                {
                    "value": "yearly",
                    "label": "Yearly",
                    "description": "Two months free.",
                },
            ],
        },
        "expects": [
            "<fieldset",
            "<legend",
            'name="interval"',
            'value="yearly"',
            "Two months free.",
        ],
    },
    "select": {
        "context": {
            "name": "plan",
            "label": "Plan",
            "placeholder": "Select a plan",
            "value": "pro",
            "options": [
                {"value": "starter", "label": "Starter"},
                {"value": "pro", "label": "Pro"},
                {"value": "enterprise", "label": "Enterprise", "disabled": True},
            ],
        },
        "expects": [
            "<select",
            'id="id_plan"',
            'value="pro"',
            "Select a plan",
            "Enterprise",
        ],
    },
    "switch": {
        "context": {
            "name": "alerts",
            "label": "Security alerts",
            "description": "Email me about new sign-ins.",
            "checked": True,
            "trailing": True,
        },
        "expects": [
            'role="switch"',
            'id="id_alerts"',
            "checked",
            "dr-switch--trailing",
        ],
    },
    "table": {
        "context": {
            "caption": "API keys",
            "columns": [
                "Name",
                {"label": "Key", "mono": True},
                {"label": "Requests", "align": "end"},
            ],
            "rows": [
                ["Production", "sk_4f2a", "18,204"],
                ["Staging", "sk_9c1e", "912"],
            ],
        },
        "expects": [
            "<caption",
            '<th scope="col" class="dr-table__head">Name</th>',
            "dr-table__head--end",
            '<td class="dr-table__cell dr-table__cell--mono">sk_4f2a</td>',
            '<td class="dr-table__cell dr-table__cell--end">912</td>',
        ],
    },
    "tabs": {
        "context": {
            "active": "email",
            "tabs": [
                {"id": "account", "label": "Account", "body": "Account settings"},
                {"id": "email", "label": "Email", "body": "Email settings"},
                {"id": "usage", "label": "Usage", "disabled": True},
            ],
        },
        "expects": [
            'role="tablist"',
            'id="tabs-tab-email"',
            'aria-controls="tabs-panel-email"',
            'role="tabpanel"',
            "Email settings",
        ],
    },
    "textarea": {
        "context": {
            "name": "reason",
            "label": "Reason for cancelling",
            "value": "Too expensive",
            "maxlength": 280,
        },
        "expects": [
            "<textarea",
            'id="id_reason"',
            'maxlength="280"',
            ">Too expensive</textarea>",
            "<span data-dr-textarea-count>13</span> / 280",
        ],
    },
    "toast": {
        "context": {
            "messages": [
                _Message("Changes saved", "success"),
                _Message("Couldn't reach Stripe", "error"),
            ]
        },
        "expects": [
            "data-dr-toast-region",
            "dr-toast--success",
            "Changes saved",
            'class="dr-toast dr-toast--error"',
            'role="alert"',
        ],
    },
    "tooltip": {
        "context": {
            "label": "Search",
            "text": "Search everything",
            "shortcut": "⌘K",
            "side": "right",
        },
        "expects": [
            "dr-tooltip--right",
            'role="tooltip"',
            'aria-describedby="tooltip"',
            'id="tooltip"',
            "<kbd",
        ],
    },
}


@pytest.fixture(scope="module", autouse=True)
def _django_settings():
    """Rendering a number localises it, which reads settings and the app
    registry; set up the bare minimum once rather than depending on a project's
    settings module.

    Thousand separators are switched on so that a number printed into a URL or
    an attribute a script reads shows up here if it is ever left localised."""
    from django.conf import settings

    if not settings.configured:
        settings.configure(USE_THOUSAND_SEPARATOR=True)
        django.setup()


@pytest.fixture(scope="module")
def kit_dir(tmp_path_factory, ui_zips):
    """Every component, installed into one templates directory by the real CLI."""
    templates_dir = tmp_path_factory.mktemp("kit-templates")
    result = run_add(
        *UI_COMPONENTS, "--templates-dir", str(templates_dir), cwd=templates_dir
    )
    assert result.returncode == 0, result.stdout
    return templates_dir


@pytest.fixture(scope="module")
def engine(kit_dir):
    return Engine(dirs=[str(kit_dir)])


def _include_path(component):
    return f"components/ui/{component}/{component}.html"


def _render(engine, component, context):
    template = engine.get_template(_include_path(component))
    # A CSRF token, as a request context would supply: the components that post
    # a form print it, and the tag reads settings.DEBUG when it is missing.
    return template.render(Context({"csrf_token": "test-token", **context}))


def test_samples_cover_the_whole_kit():
    """A component with no sample here would ship unrendered by any test."""
    assert sorted(SAMPLES) == sorted(UI_COMPONENTS)


def test_kit_matches_the_template_directories():
    """``UI_COMPONENTS`` is the kit: nothing on disk is missing from it."""
    on_disk = sorted(
        path.name
        for path in UI_TEMPLATES.iterdir()
        if path.is_dir() and (path / "cookiecutter.json").is_file()
    )
    assert on_disk == sorted(UI_COMPONENTS)


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_template_directory_has_the_shape_add_expects(component):
    """``add`` renders ``<name>/{{ cookiecutter.project_slug }}/<name>.html`` with
    ``project_slug`` pinned to the component's own name; a README sits beside it."""
    root = UI_TEMPLATES / component
    config = json.loads((root / "cookiecutter.json").read_text(encoding="utf-8"))

    assert config == {"project_slug": component}
    assert (root / "{{ cookiecutter.project_slug }}" / f"{component}.html").is_file()
    assert (root / "README.md").is_file()


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_readme_documents_install_and_include(component):
    """The README names the command that installs the component and the path it
    is then includable at."""
    readme = (UI_TEMPLATES / component / "README.md").read_text(encoding="utf-8")

    assert f"djangorocket add {component}" in readme
    assert f'{{% include "{_include_path(component)}"' in readme
    assert f"<templates_dir>/components/ui/{component}/{component}.html" in readme


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_add_installs_a_clean_template(kit_dir, component):
    rendered = kit_dir / COMPONENTS_SUBDIR / component / f"{component}.html"
    assert rendered.is_file()

    text = rendered.read_text(encoding="utf-8")
    # No cookiecutter/jinja scaffolding should survive into the generated file.
    assert "{{ cookiecutter" not in text
    assert "{% raw %}" not in text and "{% endraw %}" not in text
    # The usage example names the path the component is actually includable at.
    assert f'{{% include "{_include_path(component)}"' in text
    # Only the README is documentation; it is not installed into the project.
    assert not (rendered.parent / "README.md").exists()


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_component_renders_its_sample(engine, component):
    sample = SAMPLES[component]
    html = _render(engine, component, sample["context"])

    for fragment in sample["expects"]:
        assert fragment in html, f"{fragment!r} missing from {component}:\n{html}"
    # Nothing template-shaped leaks through unrendered.
    assert "{{" not in html and "{%" not in html
    # The first include on a page carries the component's styles.
    assert "<style>" in html


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_omit_assets_drops_style_and_script(engine, component):
    """Every include after the first passes ``omit_assets=True`` so the shared
    assets are written once; what is left is the component's markup alone."""
    context = {**SAMPLES[component]["context"], "omit_assets": True}
    html = _render(engine, component, context)

    assert "<style" not in html
    assert "<script" not in html
    assert SAMPLES[component]["expects"][0] in html


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_component_renders_without_any_props(engine, component):
    """A bare include is a mistake, but it must not take the page down with a
    template error."""
    _render(engine, component, {})


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_component_escapes_what_it_is_given(engine, component):
    """Props are data. A value carrying markup is printed as text, never as
    markup, unless the caller marked it safe."""
    payload = '<img src=x onerror="alert(1)">'

    def poison(value):
        if isinstance(value, str):
            return payload
        if isinstance(value, dict):
            return {key: poison(item) for key, item in value.items()}
        if isinstance(value, list):
            return [poison(item) for item in value]
        return value

    context = {
        key: poison(value)
        for key, value in SAMPLES[component]["context"].items()
        # Objects, not strings: Django's messages and a Page carry no markup of
        # their own to poison here.
        if key not in {"messages", "page_obj"}
    }
    html = _render(engine, component, context)

    assert "<img src=x" not in html


@pytest.mark.parametrize("component", UI_COMPONENTS)
def test_component_ships_light_and_dark_fallbacks(kit_dir, component):
    """One visual language across the kit: each component reads the shared
    design-system properties, with a light fallback and a dark one."""
    text = (kit_dir / COMPONENTS_SUBDIR / component / f"{component}.html").read_text(
        encoding="utf-8"
    )

    assert "var(--color-text, #0a0a0a)" in text
    assert "var(--color-text, #fafafa)" in text
    assert ':where(.dark, [data-theme="dark"])' in text


# -- behaviour specific to one component ------------------------------------


def test_button_keeps_every_variant_and_size(engine):
    """The variants and sizes a caller can name all have a rule behind them."""
    text = engine.get_template(_include_path("button")).source

    for variant in ("primary", "secondary", "outline", "ghost", "destructive", "link"):
        html = _render(engine, "button", {"label": "Save", "variant": variant})
        assert f"dr-btn--{variant}" in html
        # Ghost is the base button with a hover fill, so it needs no rule of its
        # own at rest; every other variant does.
        if variant != "ghost":
            assert f".dr-btn--{variant} {{" in text, variant
    for size in ("sm", "lg"):
        assert f".dr-btn--{size} {{" in text, size


def test_input_wires_help_and_error_to_the_control(engine):
    html = _render(
        engine,
        "input",
        {
            "name": "email",
            "label": "Email",
            "help_text": "For receipts.",
            "omit_assets": True,
        },
    )

    assert 'aria-describedby="id_email-help"' in html
    assert 'id="id_email-help"' in html
    assert "aria-invalid" not in html
    assert "value=" not in html


def test_input_prints_a_falsy_value(engine):
    """``0`` is a value. Only an absent one leaves the attribute off."""
    html = _render(engine, "input", {"name": "seats", "type": "number", "value": 0})

    assert 'value="0"' in html


def test_select_accepts_django_choices(engine):
    """``(value, label)`` pairs -- what a model or form field hands over -- work
    as options, and the current value is the one selected."""
    html = _render(
        engine,
        "select",
        {
            "name": "plan",
            "options": [("starter", "Starter"), ("pro", "Pro")],
            "value": "pro",
            "omit_assets": True,
        },
    )
    compact = " ".join(html.split())

    assert '<option value="pro" selected > Pro </option>' in compact
    assert '<option value="starter" > Starter </option>' in compact


def test_select_matches_a_non_string_value(engine):
    """A model's integer primary key selects the option whose value is its text."""
    html = _render(
        engine,
        "select",
        {
            "name": "team",
            "options": [(1, "Core"), (2, "Growth")],
            "value": 2,
            "omit_assets": True,
        },
    )
    compact = " ".join(html.split())

    assert '<option value="2" selected > Growth </option>' in compact
    assert '<option value="1" > Core </option>' in compact


def test_radio_group_checks_only_the_current_value(engine):
    html = _render(
        engine,
        "radio-group",
        {**SAMPLES["radio-group"]["context"], "omit_assets": True},
    )

    assert html.count("checked") == 1
    assert 'id="id_interval_0"' in html and 'id="id_interval_1"' in html


def test_dialog_without_a_form_action_posts_nothing(engine):
    """No ``form_action``: the confirm button is a plain button the page listens
    to, and no form (or CSRF token) is rendered."""
    html = _render(
        engine,
        "dialog",
        {"dialog_id": "confirm", "title": "Are you sure?", "omit_assets": True},
    )

    assert "<form" not in html
    assert "csrfmiddlewaretoken" not in html
    assert "data-dr-dialog-confirm" in html


def test_tabs_default_to_the_first_tab(engine):
    context = {"tabs": SAMPLES["tabs"]["context"]["tabs"], "omit_assets": True}
    html = " ".join(_render(engine, "tabs", context).split())

    assert (
        'id="tabs-tab-account" aria-controls="tabs-panel-account" aria-selected="true"'
        in html
    )
    assert (
        'id="tabs-tab-email" aria-controls="tabs-panel-email" aria-selected="false"'
        in html
    )
    # Exactly one panel is visible.
    assert html.count("data-dr-tabs-panel hidden") == 2


def test_tabs_nav_mode_renders_links_not_panels(engine):
    html = _render(
        engine,
        "tabs",
        {
            "nav": True,
            "active": "billing",
            "tabs": [
                {"id": "account", "label": "Account", "href": "/settings/"},
                {"id": "billing", "label": "Billing", "href": "/settings/billing/"},
            ],
            "omit_assets": True,
        },
    )
    compact = " ".join(html.split())

    assert "<nav" in html
    assert 'href="/settings/billing/" aria-current="page">Billing</a>' in compact
    assert html.count("aria-current") == 1
    assert "role=" not in html
    assert "data-dr-tabs" not in html


def test_table_with_no_rows_says_so(engine):
    html = _render(
        engine, "table", {"columns": ["Name", "Key"], "rows": [], "omit_assets": True}
    )

    assert 'colspan="2"' in html
    assert "Nothing to show yet." in html


def test_toast_maps_message_levels_to_variants(engine):
    """``messages.success`` and ``messages.error`` get their own look; the other
    levels read as the default toast rather than as an unstyled class."""
    html = _render(
        engine,
        "toast",
        {
            "messages": [
                _Message("Saved", "success"),
                _Message("Failed", "error"),
                _Message("Heads up", "warning"),
                {"title": "Revoked", "variant": "destructive"},
            ],
            "omit_assets": True,
        },
    )

    assert html.count("dr-toast--success") == 1
    assert html.count("dr-toast--error") == 2
    assert html.count("dr-toast--default") == 1
    assert "dr-toast--warning" not in html
    assert "dr-toast--destructive" not in html
    # Errors stay until dismissed.
    assert html.count("data-dr-toast-sticky") == 2


def test_toast_duration_survives_number_localisation(engine):
    """The duration is read by script, so it must be printed as a bare integer
    whatever the project's number formatting is."""
    html = _render(engine, "toast", {"duration": 12000, "omit_assets": True})

    assert 'data-dr-toast-duration="12000"' in html


def _page_links(html):
    """The cells of a rendered pagination, in order: numbers and ellipses."""
    cells = []
    for chunk in html.split("<")[1:]:
        tag, _, text = chunk.partition(">")
        text = text.strip()
        if "dr-pagination__ellipsis" in tag:
            cells.append("…")
        elif "dr-pagination__link" in tag and text.isdigit():
            cells.append(int(text))
    return cells


@pytest.mark.parametrize(
    "number, expected",
    [
        (1, [1, 2, "…", 20]),
        (2, [1, 2, 3, "…", 20]),
        (7, [1, "…", 6, 7, 8, "…", 20]),
        (19, [1, "…", 18, 19, 20]),
        (20, [1, "…", 19, 20]),
    ],
)
def test_pagination_elides_the_middle(engine, number, expected):
    """First, last, and the current page with a neighbour each side; an ellipsis
    for each run left out. The row never grows with the page count."""
    html = _render(
        engine, "pagination", {"page_obj": _page(number), "omit_assets": True}
    )

    assert _page_links(html) == expected


def test_pagination_ends_have_no_dead_links(engine):
    first = _render(engine, "pagination", {"page_obj": _page(1), "omit_assets": True})
    last = _render(engine, "pagination", {"page_obj": _page(20), "omit_assets": True})

    assert 'rel="prev"' not in first and 'rel="next"' in first
    assert 'rel="next"' not in last and 'rel="prev"' in last
    assert first.count('aria-disabled="true"') == 1
    assert last.count('aria-disabled="true"') == 1


def test_pagination_renders_nothing_for_a_single_page(engine):
    single = Paginator(range(5), 10).page(1)

    assert (
        _render(engine, "pagination", {"page_obj": single, "omit_assets": True}).strip()
        == ""
    )
    shown = _render(
        engine,
        "pagination",
        {"page_obj": single, "always_show": True, "omit_assets": True},
    )
    assert "dr-pagination" in shown


def test_pagination_links_survive_thousand_separators(engine):
    """A page number in a URL is never localised: page 1234 links to
    ``page=1234``, not ``page=1,234``."""
    page = Paginator(range(20000), 10).page(1234)
    html = _render(engine, "pagination", {"page_obj": page, "omit_assets": True})

    assert 'href="?page=1233"' in html
    assert 'href="?page=1235"' in html
    assert "page=1," not in html


def test_field_components_take_a_bound_form_field(engine):
    """The READMEs show a form field's attributes passed straight in as props;
    that example has to work against a real bound, invalid form."""
    from django import forms

    class SignupForm(forms.Form):
        email = forms.EmailField(label="Email", help_text="Used for receipts.")
        plan = forms.ChoiceField(choices=[("", "Select a plan"), ("pro", "Pro")])
        seats = forms.TypedChoiceField(choices=[(0, "None"), (5, "Five")], coerce=int)

    form = SignupForm(data={"email": "not-an-email", "plan": "pro", "seats": "0"})
    assert not form.is_valid()

    html = engine.from_string("""
        {% include "components/ui/input/input.html" with name=form.email.html_name input_id=form.email.id_for_label label=form.email.label value=form.email.value help_text=form.email.help_text error=form.email.errors.0 required=form.email.field.required %}
        {% include "components/ui/select/select.html" with name=form.plan.html_name select_id=form.plan.id_for_label options=form.plan.field.choices label=form.plan.label value=form.plan.value %}
        {% include "components/ui/select/select.html" with name=form.seats.html_name select_id=form.seats.id_for_label options=form.seats.field.choices value=form.seats.value omit_assets=True %}
        """).render(Context({"form": form}))
    compact = " ".join(html.split())

    assert 'id="id_email"' in html and 'name="email"' in html
    assert 'value="not-an-email"' in html
    assert "Enter a valid email address." in html
    assert 'aria-describedby="id_email-error id_email-help"' in html
    assert '<option value="pro" selected > Pro </option>' in compact
    assert '<option value="" > Select a plan </option>' in compact
    # A choice whose value is 0 keeps it, and is the one selected.
    assert '<option value="0" selected > None </option>' in compact
    assert '<option value="5" > Five </option>' in compact
