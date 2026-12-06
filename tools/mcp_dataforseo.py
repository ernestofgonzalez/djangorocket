#!/usr/bin/env python3
"""Start the DataForSEO MCP server for Claude Code with credentials from .env.

Claude Code does not read `.env`: a project MCP server gets only the
environment Claude Code itself was launched with. This bridges the two. It
reads DATAFORSEO_LOGIN and DATAFORSEO_PASSWORD from the root `.env` (a value
already in the shell environment wins) and runs the server over stdio.

    python3 tools/mcp_dataforseo.py           start; what .mcp.json runs
    python3 tools/mcp_dataforseo.py --check   report where each credential was
                                              found, start nothing

The server is published to npm, so `npx` has to be on PATH; nothing is
installed up front, npx fetches it on first start. Its version is pinned
below; bump it here on purpose, not by accident.

See docs/marketing/seo/setup.md.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

SERVER = "dataforseo-mcp-server@3.1.3"
KEYS = ("DATAFORSEO_LOGIN", "DATAFORSEO_PASSWORD")

ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT / ".env"

# KEY=value, optional `export`, optional quotes, trailing comment on an
# unquoted value.
LINE = re.compile(r"""^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$""")
QUOTED = re.compile(r"""^"([^"]*)"|^'([^']*)'""")


def read_dotenv(path):
    values = {}
    if not path.exists():
        return values
    for line in path.read_text(encoding="utf-8").splitlines():
        match = LINE.match(line)
        if not match:
            continue
        key, rest = match.group(1), match.group(2)
        quoted = QUOTED.match(rest)
        if quoted:
            values[key] = (
                quoted.group(1) if quoted.group(1) is not None else quoted.group(2)
            )
        else:
            values[key] = re.sub(r"\s+#.*$", "", rest).strip()
    return values


def main():
    from_file = read_dotenv(ENV_FILE)
    env = dict(os.environ)
    for key in KEYS:
        if not env.get(key) and from_file.get(key):
            env[key] = from_file[key]
    missing = [key for key in KEYS if not env.get(key)]

    if "--check" in sys.argv[1:]:
        for key in KEYS:
            if os.environ.get(key):
                where = "shell"
            elif from_file.get(key):
                where = ".env"
            else:
                where = None
            print(f"{key}: {f'set ({where})' if where else 'MISSING'}")
        return 1 if missing else 0

    if missing:
        sys.stderr.write(
            f"mcp_dataforseo: {' and '.join(missing)} not set in the shell or in "
            f'{ENV_FILE}. See the "SEO research" block in .env.example.\n'
        )
        return 1

    try:
        completed = subprocess.run(
            ["npx", "-y", SERVER], cwd=str(ROOT), env=env, check=False
        )
    except OSError as err:
        sys.stderr.write(f"mcp_dataforseo: could not start npx: {err}\n")
        return 1
    return completed.returncode


if __name__ == "__main__":
    sys.exit(main())
