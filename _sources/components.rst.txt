.. _components:

=============
UI components
=============

Django Rocket comes with a kit of twenty UI components: buttons, form fields, cards, dialogs, tables and the rest of what a SaaS interface is usually made of. Each one is a single Django template. There is no package to import and no build step: a component is copied into your project, and from then on the file is yours to edit.

A new project already has six of them, and its landing page is built from those six. This page covers what ships, how to add the others, how to use a component in a template, and how to make the kit look like your product.

.. note::
   The full kit, and the six components a new project ships with, are in the development version and will be part of the next release. Version 1.0.0a2 on PyPI has ``accordion`` and ``button`` only. To use everything described here today, install from the repository:

   .. code-block:: sh

      pip install git+https://github.com/ernestofgonzalez/djangorocket

What a new project ships with
-----------------------------

``djangorocket init`` puts six components in ``src/templates/components/ui/``:

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Component
     - What it is
   * - ``alert``
     - A message that sits in the page and stays there: a notice, a confirmation, a problem that needs fixing.
   * - ``badge``
     - A small label for status, counts and categories.
   * - ``button``
     - Triggers an action. Six variants, three sizes, with icons and a loading state.
   * - ``card``
     - A bordered surface that groups one subject: a heading, its content and its actions.
   * - ``input``
     - A single-line text field with its label, help text and error message.
   * - ``switch``
     - An on/off control for a setting that applies as soon as it is flipped.

The landing page, ``src/templates/pages/index.html``, shows each of them. Open it next to the browser: every component on the page is one ``{% include %}`` line in that file, so it doubles as a set of working examples.

The page is a starting point, not a dependency. Replace it with your own whenever you are ready; nothing else in the project includes it. See `Replacing the landing page`_.

Adding a component
------------------

Run ``add`` from the project root and name the components you want:

.. code-block:: sh

   djangorocket add dialog table toast

Each one is written to its own folder inside your templates directory:

::

   src/templates/components/ui/
   ├── dialog
   │  └── dialog.html
   ├── table
   │  └── table.html
   └── toast
      └── toast.html

``add`` finds the templates directory by reading the first entry of ``TEMPLATES["DIRS"]`` in your ``settings.py``. To write somewhere else, pass ``--templates-dir``:

.. code-block:: sh

   djangorocket add tabs --templates-dir path/to/templates

The components always land in ``components/ui/<name>/`` inside that directory, so the include path is the same either way.

``add`` never overwrites a component. If one is already installed, it stops and tells you where the file is, because that file may hold your own changes. To get the stock version back, delete the component's folder and add it again.

These are the fourteen that are not installed to begin with:

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Component
     - What it is
   * - ``accordion``
     - Stacked headers that each reveal one section of content. For FAQs and settings groups.
   * - ``avatar``
     - A person or workspace, as a photo, as initials, or as a generic glyph.
   * - ``breadcrumb``
     - The path from the top of the site down to the current page, as links.
   * - ``checkbox``
     - A labelled box for a yes/no choice that takes effect when the form is submitted.
   * - ``dialog``
     - A modal window that asks for a decision or a small piece of input.
   * - ``dropdown-menu``
     - A button that opens a short list of actions or destinations.
   * - ``pagination``
     - Links between the pages of a long list. Reads a Django ``Page`` object directly.
   * - ``radio-group``
     - A set of options where exactly one can be chosen, all visible at once.
   * - ``select``
     - A labelled dropdown for picking one value from a list. Styles the native select.
   * - ``table``
     - Rows of records with the same fields, for comparing and scanning.
   * - ``tabs``
     - A row of labels that switches between panels, or between pages that share a header.
   * - ``textarea``
     - A multi-line text field with its label, help text, error message and an optional counter.
   * - ``toast``
     - Brief feedback in a corner of the screen. Renders Django's messages framework.
   * - ``tooltip``
     - A short label that appears beside a control on hover and on keyboard focus.

Using a component
-----------------

A component is an include with props:

.. code-block:: html+django

   {% include "components/ui/button/button.html" with label="Create project" %}

The props are whatever follows ``with``. Each component documents its own at the top of its template, in a comment that lists every prop, its default and what it does. The same reference, with more examples, is in the component's README in the `repository`_.

.. _repository: https://github.com/ernestofgonzalez/djangorocket/tree/main/djangorocket/templates/ui

Three things apply to every component.

**Write the assets once.** A component carries its own ``<style>`` block, and a few carry a script. Pass ``omit_assets=True`` on every include after the first one on a page, so they are written once:

.. code-block:: html+django

   {% include "components/ui/button/button.html" with label="Save" %}
   {% include "components/ui/button/button.html" with label="Cancel" variant="outline" omit_assets=True %}

**Seal the context when it matters.** ``{% include %}`` passes the whole page context down, so a view that already has a ``title`` or an ``href`` in scope would leak it into the component. Add ``only`` to pass the listed props and nothing else:

.. code-block:: html+django

   {% include "components/ui/button/button.html" with label="Cancel" variant="outline" omit_assets=True only %}

**Markup is passed marked safe.** A prop is printed as given, so plain text is escaped. Where a prop is meant to hold markup, such as a card's ``body`` or a table cell, render it in the view and mark it safe:

.. code-block:: python

   from django.template.loader import render_to_string
   from django.utils.safestring import mark_safe

   plan_actions = mark_safe(render_to_string("billing/partials/plan_actions.html"))

The field components (``input``, ``textarea``, ``select``, ``checkbox``, ``radio-group``, ``switch``) take props that line up with a bound Django form field, so a form renders without restating its labels or errors:

.. code-block:: html+django

   {% include "components/ui/input/input.html" with name=form.email.html_name input_id=form.email.id_for_label label=form.email.label value=form.email.value help_text=form.email.help_text error=form.email.errors.0 required=form.email.field.required %}

Wrapping content in a card
--------------------------

An include cannot wrap arbitrary content. For a card that holds a form, or other components, load the card's styles once with ``assets_only=True`` and write its structure by hand:

.. code-block:: html+django

   {% include "components/ui/card/card.html" with assets_only=True %}

   <div class="dr-card">
       <div class="dr-card__header">
           <div class="dr-card__heading">
               <h3 class="dr-card__title">Log in to your account</h3>
               <p class="dr-card__description">Enter your email to continue.</p>
           </div>
       </div>
       <div class="dr-card__body">
           {% include "components/ui/input/input.html" with name="email" label="Email" type="email" %}
       </div>
       <div class="dr-card__footer">
           {% include "components/ui/button/button.html" with label="Log in" type="submit" %}
       </div>
   </div>

Header, body and footer are each optional. This is how the landing page builds its grid: every tile there is a card written this way around another component.

Customizing
-----------

There are two ways to change how a component looks, and they work together.

Theme the whole kit
~~~~~~~~~~~~~~~~~~~

Every color, typeface and corner radius is read from a shared CSS custom property, with a fallback for when the page does not define it. Set a property once and every component that reads it follows:

.. code-block:: css

   :root {
       --color-primary: #1d4ed8;
       --radius-md: 12px;
       --font-body: "Inter", system-ui, sans-serif;
   }

Put the rule in ``src/tailwind_theme/static_src/src/styles.css`` and rebuild the stylesheet, or in a ``<style>`` block in ``base.html``. The properties can also be set on any element, to theme one part of a page.

.. list-table::
   :header-rows: 1
   :widths: 30 25 25 20

   * - Property
     - Falls back to
     - Dark fallback
     - Paints
   * - ``--color-text``
     - ``#0a0a0a``
     - ``#fafafa``
     - text
   * - ``--color-text-muted``
     - ``#636363``
     - ``#a1a1a1``
     - secondary text
   * - ``--color-bg``
     - ``#ffffff``
     - ``#0a0a0a``
     - the page ground
   * - ``--color-surface``
     - ``#ffffff``
     - ``#111111``
     - cards, menus, dialogs
   * - ``--color-muted``
     - ``#f5f5f5``
     - ``#1c1c1c``
     - hover and quiet fills
   * - ``--color-secondary``
     - ``#f0f0f0``
     - ``#262626``
     - soft fills
   * - ``--color-divider``
     - ``#e5e5e5``
     - ``#262626``
     - rules and outlines
   * - ``--color-input``
     - ``#d4d4d4``
     - ``#3a3a3a``
     - control borders
   * - ``--color-primary``
     - ``#171717``
     - ``#fafafa``
     - solid fills
   * - ``--color-primary-contrast``
     - ``#fafafa``
     - ``#0a0a0a``
     - text on a solid fill
   * - ``--color-success``
     - ``#047857``
     - ``#34d399``
     - positive marks
   * - ``--color-danger``
     - ``#c81e1e``
     - ``#f87171``
     - errors
   * - ``--color-danger-solid``
     - ``#dc2626``
     - ``#dc2626``
     - destructive fills
   * - ``--color-ring``
     - ``rgba(10, 10, 10, 0.14)``
     - ``rgba(250, 250, 250, 0.2)``
     - the focus ring
   * - ``--shadow-lg``
     - ``0 12px 32px rgba(0, 0, 0, 0.12)``
     - ``0 12px 32px rgba(0, 0, 0, 0.55)``
     - menus, dialogs, toasts
   * - ``--font-body``
     - ``"Geist", system-ui, sans-serif``
     - the same
     - type
   * - ``--font-mono``
     - ``"Geist Mono", ui-monospace, monospace``
     - the same
     - code, versions, ids
   * - ``--radius-md``
     - ``8px``
     - the same
     - corners

Not every component reads every property. The comment at the top of each template lists the ones it uses.

**Dark mode.** The dark fallbacks apply under any ancestor that carries the class ``dark`` or the attribute ``data-theme="dark"``. Put either on ``<html>`` to turn the whole page dark:

.. code-block:: html

   <html lang="en" data-theme="dark">

A property you define yourself wins in both themes, so if you set ``--color-primary`` on ``:root``, set its dark value under ``.dark`` or ``[data-theme="dark"]`` too.

**Fonts.** The kit is drawn in `Geist`_ and names it first in ``--font-body``. A component does not load the font: without it, type falls back to the system font. The landing page loads Geist and Geist Mono from Google Fonts in its ``head`` block. To use them on your own pages, move those three ``<link>`` lines into ``base.html``; to use another typeface, load it and point ``--font-body`` at it.

.. _Geist: https://fonts.google.com/specimen/Geist

Edit a component
~~~~~~~~~~~~~~~~

When a property is not enough, open the file. A component is plain HTML, CSS and, in a few cases, a short script, all in ``src/templates/components/ui/<name>/<name>.html``. Add a variant, change a measurement, remove a part you do not use.

Two things are worth knowing before you do:

* Class names start with ``dr-`` and each component keeps to its own prefix (``dr-btn``, ``dr-card``, ``dr-input``), so its rules do not reach the rest of your page.
* An edited component is no longer the stock one. ``add`` will not overwrite it, and a later release of Django Rocket will not update it. If you want an upstream change, delete the folder, add the component again and reapply your edit.

Replacing the landing page
--------------------------

The landing page is ``src/templates/pages/index.html``, rendered by ``index_view`` in ``src/<project_slug>/views.py``. It extends ``base.html`` and fills two blocks: ``head``, with its title, the Geist font links and the page's own layout styles, and ``body``, with the page.

To start your own page, keep the ``{% extends "base.html" %}`` line and replace the contents of the two blocks. The six components stay in ``components/ui/`` for the rest of your templates. Delete the ones you do not use: nothing else in the project includes them.

The page's layout styles read the same custom properties as the components, so anything you set while theming the kit applies to it as well.
