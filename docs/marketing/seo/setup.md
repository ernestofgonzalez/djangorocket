# Setup

One-time access setup for the data sources the research runbook needs: Google
Search Console and DataForSEO, plus Semrush as an optional extra. Each ends
with a check that proves it worked. Nothing here is committed: the key and the
credentials go under the gitignored [`data/`](data/) directory or the gitignored
root `.env`. The variables are listed with their meaning in the "SEO research"
block at the end of [`.env.example`](../../../.env.example); copy that block
into `.env` and fill it in. The full list is at the
[end of this page](#environment-variables).

## 1. Google Search Console

Search Console is reached as a **service account**: a Google identity with a key
file, which Search Console treats like any other user. No OAuth consent screen,
no browser login, no refresh token to rotate.

### Create the service account and its key

In the Google Cloud console, with a project selected (any project works; create
one if there is none):

1. **Enable the API.** APIs & Services, Library, search for _Google Search
   Console API_, open it, Enable. The API id is `searchconsole.googleapis.com`.
2. **Create the account.** IAM & Admin, Service Accounts, Create service
   account. Name it `seo-search-console`. Skip both optional steps: it needs
   **no project role**, because Search Console grants its own permissions in the
   next section. Done.
3. **Create a key.** Open the new account, Keys tab, Add key, Create new key,
   JSON, Create. The browser downloads a file named like
   `<project>-1a2b3c4d.json`.

The same three steps from a terminal with `gcloud` signed in, substituting the
project id:

```
gcloud services enable searchconsole.googleapis.com --project <project>
gcloud iam service-accounts create seo-search-console \
  --project <project> --display-name "SEO Search Console export"
gcloud iam service-accounts keys create docs/marketing/seo/data/gsc-service-account.json \
  --project <project> \
  --iam-account seo-search-console@<project>.iam.gserviceaccount.com
```

If key creation is refused with a policy error, the organisation policy
`iam.disableServiceAccountKeyCreation` is on for the project and has to be
lifted for it first.

### Give the account access to the property

Search Console permissions are granted in Search Console, by a property
**Owner**, not in IAM:

1. Open https://search.google.com/search-console and pick the property. A
   domain property is listed as `example.com`; a URL-prefix property as
   `https://example.com/`. Note which — it is part of every query.
2. Settings (bottom of the left sidebar), Users and permissions, Add user.
3. Email: the account's address, which is the `client_email` field in the key
   file, e.g. `seo-search-console@<project>.iam.gserviceaccount.com`.
   Permission: **Restricted**. Add.

### Place the key

Move the downloaded JSON to
`docs/marketing/seo/data/gsc-service-account.json`. That directory is
gitignored. Or leave it elsewhere and set
`GSC_SERVICE_ACCOUNT_KEY=/path/to/key.json` in the root `.env` (the entry is in
`.env.example`).

**There is no export script in this repo yet.** Two ways to get the rows the
inventory and audit steps read, in order of preference:

- Export from the Search Console UI (Performance, the export button) into
  `data/gsc-current-<start>_<end>.csv` and
  `data/gsc-previous-<start>_<end>.csv`, two comparable windows. This needs no
  service account at all, and is enough for a first run.
- Write the exporter when a second run makes the UI export tedious: the
  `searchanalytics.query` endpoint with the key above, saving the same two
  CSVs. Keep it in `tools/`, beside `mcp_dataforseo.py`, and document the
  command here when it exists.

The service-account setup above is still worth doing once: it is what any
exporter, now or later, authenticates with.

## 2. DataForSEO

Keyword volume, difficulty and intent, related and suggested keywords, what a
competitor domain ranks for, and the live Google SERP for a keyword.
Pay-as-you-go, prepaid, HTTP basic auth. Claude Code reaches it through
DataForSEO's own MCP server, declared for this repo in `.mcp.json`.

### Account

1. Register at https://app.dataforseo.com/register and confirm the email.
2. In the dashboard, open **API Access**
   (https://app.dataforseo.com/api-access). It shows the **API login** and a
   generated **API password**. Neither is the dashboard login: the API login may
   be a generated string rather than the email, and the API password can be
   regenerated there if it is ever exposed.
3. Add funds under **Billing**. The minimum top-up is $50, funds do not expire
   and there is no monthly fee.
4. Put both values in the root `.env`, which is gitignored. The entries are in
   `.env.example` under "SEO research"; nothing in the package or a generated
   project reads them:

   ```
   DATAFORSEO_LOGIN=the-api-login
   DATAFORSEO_PASSWORD=the-api-password
   ```

5. Check that the credentials are found, then that DataForSEO accepts them. The
   second call is free:

   ```
   python3 tools/mcp_dataforseo.py --check
   curl -s -u "$DATAFORSEO_LOGIN:$DATAFORSEO_PASSWORD" https://api.dataforseo.com/v3/appendix/user_data
   ```

   For the `curl`, export the two variables into the shell first. A `20000`
   status with a `money.balance` field is a pass. `40100` means the login or
   password is not what the API Access page shows; copy them again from there.

### MCP server

`.mcp.json` at the repo root declares a `dataforseo` server that runs
[`tools/mcp_dataforseo.py`](../../../tools/mcp_dataforseo.py). The script reads
the two credentials from `.env` (Claude Code does not read `.env` itself) and
starts `dataforseo-mcp-server`, pinned to one version, over stdio. The server
is published to npm, so `npx` has to be on PATH even though this repo is
Python; nothing is installed up front — `npx` fetches it on first start, which
takes a minute.

1. Start Claude Code in the repo. The first time, it asks whether to use the
   project's MCP server; approve it.
2. `/mcp` lists `dataforseo` as connected. Ask Claude for the search volume of a
   keyword: an answer with a number is the check.
3. If no prompt appears and `/mcp` does not list it, the server was declined
   once: Claude Code records that as `"disabledMcpjsonServers": ["dataforseo"]`
   in the untracked `.claude/settings.local.json`, and keeps it off in every
   later session. Move the name to `enabledMcpjsonServers` there — where it
   already is by default in this repo — and restart. Servers attach only at
   session start.

The server exposes four tools, not one per endpoint: `docs_list_sections`,
`docs_index` and `docs_search` read DataForSEO's own API documentation, and
`api_request` makes an authenticated call to any endpoint by `method`, `path`
and `data`. So a Labs call is `api_request` with path
`/v3/dataforseo_labs/google/keyword_overview/live` and the usual task array as
`data`; the response comes back flattened to its `items`, without the per-task
cost field. The runbooks name endpoints by these paths.

Two things the server does not say: the live SERP endpoints accept one task per
request through it (a batch body is silently cut to its first task), and with
the default AI-optimised response the people-also-ask block may be trimmed, so a
SERP pull for PAA needs `noAiMode`. For a run of several keywords it is simpler
to call the API directly from a script with the two credentials and save each
raw response under `data/dataforseo/<date>/`.

The SERP call the research step makes, for reference, outside the MCP server:

```
curl -s -u "$DATAFORSEO_LOGIN:$DATAFORSEO_PASSWORD" \
  -H "content-type: application/json" \
  https://api.dataforseo.com/v3/serp/google/organic/live/advanced \
  -d '[{"keyword":"django saas boilerplate","location_name":"United States","language_code":"en","depth":10}]'
```

`https://sandbox.dataforseo.com` answers the same routes with canned data at no
cost, for trying the shape of a request.

### What it costs

| Call                                            | Price                                 |
| ----------------------------------------------- | ------------------------------------- |
| Labs (keywords, difficulty, ranked keywords, …) | $0.012 per task + $0.00012 per row    |
| SERP, Google organic, live, 10 results          | $0.002 per keyword, same again per 10 |
| SERP, standard queue instead of live            | $0.0006 per keyword                   |

A full research run, a handful of competitors and a few hundred candidate
keywords, is about a dollar. The $50 minimum deposit is the real cost.

## 3. Semrush (optional)

A second opinion on keyword volume and difficulty through the Semrush connector
in Claude Code. The connector is authorised in Claude Code's connector settings
and needs no variable here; what it needs is **API units**, which a Semrush
subscription may or may not include, and it refuses every call, including
listing the available reports, while the balance is zero.

1. Check the plan: Starter, Pro+ and the legacy Pro and Guru plans include
   50,000 units a month for the MCP server, refreshed on the renewal date and
   not rolled over. Advanced and Business include none; larger unit packages are
   sold through sales.
2. If units are needed, https://www.semrush.com/mcp-access shows the options.
3. Ask Claude to list Semrush keyword reports; a report list instead of a
   `no_api_units` error is the check.

## Environment variables

Every variable the SEO tooling reads, all in the root `.env` and all documented
in `.env.example`. None is read by the CLI, the templates or a generated
project; unset, each one only stops the tool that needs it.

| Variable                  | Read by                                     | Value                                                                                             |
| ------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `DATAFORSEO_LOGIN`        | `tools/mcp_dataforseo.py`, the MCP server   | The API login from the dashboard's API Access page; may be a generated string, not the email.     |
| `DATAFORSEO_PASSWORD`     | `tools/mcp_dataforseo.py`, the MCP server   | The generated API password from the same page, not the dashboard password.                        |
| `GSC_SERVICE_ACCOUNT_KEY` | a Search Console exporter, when one exists  | Path to the service-account JSON key. Default `docs/marketing/seo/data/gsc-service-account.json`. |

Semrush, when used, needs no variable: the connector is authorised in Claude
Code's connector settings, and only its API unit balance matters.
