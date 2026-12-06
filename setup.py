import io
import os
import subprocess
import sys

from setuptools import find_packages, setup
from setuptools.command.build_py import build_py

VERSION = "1.0.0a2"


def get_long_description():
    with io.open(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md"),
        encoding="utf8",
    ) as fp:
        return fp.read()


class CustomBuildCommand(build_py):
    """Zip each template into the package before the package is assembled.

    ``djangorocket add`` renders ``templates/ui/<name>.zip`` rather than the
    directory beside it (see ``djangorocket/components.py``), and the zips are
    gitignored build artifacts, so they have to be built here for a wheel or an
    sdist to contain them.

    Note that ``pip install -e .`` does not reach this code: setuptools reports
    the customization as incompatible with an editable install and skips it,
    which is why CI, which installs editable, has never needed it -- the tests
    that exercise ``add`` build the zips they use themselves.
    """

    def run(self):
        root = os.path.dirname(os.path.abspath(__file__))
        script_path = os.path.join(root, "tools", "zip_templates.py")
        if not os.path.exists(script_path):
            raise FileNotFoundError(f"Script not found: {script_path}")

        print("Running zip_templates.py to zip all templates...")
        # sys.executable, not "python": this has to be the interpreter that is
        # running the build. A bare "python" is whatever PATH happens to resolve
        # first, which commonly does not exist at all -- most Linux images and
        # current macOS ship only python3 -- and which, when it is a different
        # interpreter than the build, inherits the PYTHONPATH pip set for its
        # isolated build environment and starts up unable to import even the
        # standard library.
        #
        # cwd, because zip_templates.py resolves ./djangorocket/templates
        # relative to the working directory rather than to itself.
        subprocess.check_call([sys.executable, script_path], cwd=root)

        # Continue with the standard build process
        super().run()


setup(
    name="djrocket",
    description="CLI tool to add applications and UI templates to any Django website.",
    long_description=get_long_description(),
    long_description_content_type="text/markdown",
    author="Ernesto González",
    version=VERSION,
    license="Apache License, Version 2.0",
    # Without the exclude, the repo's own test suite installs as a top-level
    # ``tests`` package in the user's site-packages.
    packages=find_packages(exclude=["tests", "tests.*"]),
    include_package_data=True,
    install_requires=[
        "click",
        "click-default-group>=1.2.3",
        "cookiecutter",
    ],
    entry_points={
        "console_scripts": [
            "djangorocket = djangorocket.cli:main",
        ]
    },
    url="https://github.com/ernestofgonzalez/djangorocket",
    project_urls={
        "Documentation": "https://djangorocket.com/",
        "Changelog": "https://djangorocket.com/changelog.html",
        "Source code": "https://github.com/ernestofgonzalez/djangorocket",
        "Issues": "https://github.com/ernestofgonzalez/djangorocket/issues",
        "CI": "https://github.com/ernestofgonzalez/djangorocket/actions",
    },
    python_requires=">=3.10",
    classifiers=[
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Framework :: Django :: 5.0",
        "Framework :: Django :: 5.1",
        "Framework :: Django :: 5.2",
    ],
    cmdclass={
        "build_py": CustomBuildCommand,
    },
)
