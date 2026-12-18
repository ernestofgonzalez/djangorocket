.. _changelog:

=========
Changelog
=========

.. _unreleased:

Unreleased
----------

* Changed the documentation site to a new look and gave it a home page with a pre-flight checklist. What the home page used to say is now :doc:`Getting started <getting-started>`
* Changed the landing page of a generated project to showcase the UI kit: it is built from ``card``, ``button``, ``badge``, ``input``, ``switch`` and ``alert``, shows how to add and customize the rest, and links to the new :doc:`UI components <components>` guide
* Added those six components to every generated project, pre-installed in ``src/templates/components/ui/``, so the landing page renders with no ``add`` step
* Added a :doc:`UI components <components>` page to the documentation, covering what ships, ``djangorocket add``, using a component in a template, theming and editing
* Changed ``djangorocket add`` to refuse a component that is already installed with a message naming it and how to reinstall it, instead of ``Error: Error: "<path>" directory already exists``
* Added eighteen UI components to ``djangorocket add``: ``alert``, ``avatar``, ``badge``, ``breadcrumb``, ``card``, ``checkbox``, ``dialog``, ``dropdown-menu``, ``input``, ``pagination``, ``radio-group``, ``select``, ``switch``, ``table``, ``tabs``, ``textarea``, ``toast`` and ``tooltip``
* Added dark fallbacks to every component, applied under an ancestor with ``.dark`` or ``data-theme="dark"``
* Added ``outline``, ``destructive`` and ``link`` variants to ``button``
* Changed ``accordion`` and ``button`` to the kit's neutral look: Geist type, 8px corners, 1px rules and a neutral primary. Their props, markup and behaviour are unchanged, but ``button``'s ``secondary`` variant is now a soft fill (the outlined look is ``outline``), ``ghost`` no longer trims its padding (``link`` does), and ``lg`` is 40px rather than 48px
* Changed the custom properties the components read. ``--color-accent``, ``--color-accent-600``, ``--color-accent-700``, ``--font-heading``, ``--font-heading-weight`` and ``--space-*`` are no longer used; solid fills now come from ``--color-primary`` and ``--color-primary-contrast``, and type from ``--font-body``

.. _v_1_0_0a2:

1.0.0a2 (2026-10-02)
--------------------

* Published the CLI to PyPI as ``djrocket`` -- ``pip install djrocket`` installs the ``djangorocket`` command
* Added ``djangorocket add`` to install a UI template into an existing project, resolving each component by name and refusing an unknown one
* Added one-command onboarding to generated projects: ``make bootstrap`` creates the virtualenv, installs dependencies, starts Postgres and Redis, and applies migrations
* Added a README to generated projects, covering the project layout, every ``make`` target, the Tailwind workflow and what to set when deploying
* Added an end-to-end test suite that bakes a project, boots it and renders its landing page
* Changed the templates to ship as package data, so ``init`` and ``add`` work from a ``pip`` install
* Changed ``init`` to pick a project directory and host ports that are free, so several generated projects can run on one machine
* Changed ``init`` to run the post-generation hook, so a generated project gets a pre-populated ``.env`` and boots with no further configuration
* Changed ``init`` to report the new project's absolute path instead of a ``cd`` hint
* Upgraded generated projects to Django 5.2.17 and added support for Python 3.10 to 3.14
* Pinned the services a generated project boots to ``postgres:18`` and ``redis:8-alpine``
* Fixed every page of a generated project returning a 500 on Python 3.14
* Fixed the compiled Tailwind stylesheet being excluded from generated projects by the template's ``.gitignore``
* Fixed a ``pkg_resources`` crash in generated projects on Python 3.12 and later
* Fixed ``make test`` discovering no tests in a generated project, and made the bundled suite pass from a clean scaffold
* Fixed ``psycopg2`` failing to build on modern CPython, by pinning 2.9.10

.. _v_1_0_0a1:

1.0.0a1 (2025-04-05)
---------------------------

* Added command line interface with `init`

.. _v_0_6_0:

0.6.0 (2025-01-24)
------------------

* Upgrade to Django 5 (:issue:`47`)

.. _v_0_5_0:

0.5.0 (2025-01-01)
------------------

* Added search with OpenSearch
* Added settings for Mixpanel
* Added error logging with Sentry

.. _v_0_4_3:

0.4.3 (2023-08-11)
------------------

* Fix typo in namespace (:issue:`41`)

.. _v_0_4_2:

0.4.2 (2023-06-07)
------------------

* Fixed the missing Sign In with Google button in the `auth/pages/login.html` template (:issue:`38`)
* Fixed an incorrect assign of the Google account name to `user.email` when creating the account with Google (:issue:`38`)

.. _v_0_4_1:

0.4.1 (2023-06-06)
------------------

* Fixed `createsuperuser` command (:issue:`36`)

.. _v_0_4_0:

0.4.0 (2023-01-27)
------------------

* Added sign in with Google (:issue:`8`)

.. _v_0_3_0:

0.3.0 (2023-01-18)
------------------

* Added a `docker-compose.yml` file to set up Postgres and Redis instances (:issue:`23`)
* Changed index template to add links to documentation and source code (:issue:`23`)

.. _v_0_2_0:

0.2.0 (2023-01-17)
------------------

* Added a pre-populated `.env` file (:issue:`20`)

.. _v_0_1_0:

0.1.0 (2023-01-17)
------------------

* Added billing with Stripe (:issue:`6`)

* Added authentication with custom user model (:issue:`4`)