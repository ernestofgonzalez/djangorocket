"""Syntax colours for the documentation site, one style per colour scheme.

``conf.py`` names these as ``pygments_style`` and ``pygments_dark_style``. The
colours are the same ones ``_static/css/rocket.css`` defines as ``--dr-*``
custom properties, so a code sample reads as part of the page rather than as a
screenshot of someone else's editor. Change a colour there and here together.

Every foreground below keeps at least 4.5:1 against its background.
"""

from pygments.style import Style
from pygments.token import (
    Comment,
    Error,
    Generic,
    Keyword,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Text,
    Token,
)


def _rules(*, ink, quiet, flame, pine, amber, sky, body, berry):
    return {
        Token: ink,
        Text: ink,
        Comment: f"italic {quiet}",
        Comment.Preproc: f"noitalic {flame}",
        Keyword: f"bold {flame}",
        Keyword.Constant: f"nobold {amber}",
        Keyword.Type: f"nobold {sky}",
        Operator: body,
        Operator.Word: f"bold {flame}",
        Punctuation: body,
        Name: ink,
        Name.Attribute: amber,
        Name.Builtin: sky,
        Name.Class: f"bold {sky}",
        Name.Decorator: amber,
        Name.Exception: berry,
        Name.Function: sky,
        Name.Tag: flame,
        Name.Variable: ink,
        Number: amber,
        String: pine,
        String.Escape: amber,
        String.Interpol: amber,
        Generic.Heading: f"bold {ink}",
        Generic.Subheading: f"bold {body}",
        Generic.Prompt: quiet,
        Generic.Output: body,
        Generic.Emph: "italic",
        Generic.Strong: "bold",
        Generic.Inserted: pine,
        Generic.Deleted: berry,
        Generic.Error: berry,
        Error: berry,
    }


class RocketLight(Style):
    """On ``--dr-paper`` in the light scheme."""

    background_color = "#faf9f1"
    highlight_color = "#ffe9a8"
    styles = _rules(
        ink="#1b2a21",
        quiet="#626c5e",
        flame="#ad3908",
        pine="#0a6847",
        amber="#825400",
        sky="#1d5bb0",
        body="#36423a",
        berry="#b02a52",
    )


class RocketDark(Style):
    """On ``--dr-sunken`` in the dark scheme."""

    background_color = "#111511"
    highlight_color = "#4a3d10"
    styles = _rules(
        ink="#f0efe3",
        quiet="#959d88",
        flame="#ff9a5c",
        pine="#7fe0b3",
        amber="#ffd166",
        sky="#8cc2ff",
        body="#cfd1c2",
        berry="#ff8fab",
    )
