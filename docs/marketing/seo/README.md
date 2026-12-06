# SEO

How organic-search work for Django Rocket is decided, briefed, written, checked
and published, and the standing facts every one of those steps reads before it
asks a question. The skills are generic; this directory is what makes them
ours.

## The pipeline

Thirty-nine skills in `.github/skills/marketing/seo/`, symlinked into
`.claude/skills/` so Claude Code lists them. They are a vendored copy of
[RomeoSEO/seo-skills](https://github.com/RomeoSEO/seo-skills), MIT-licensed, at upstream commit `e2fed0c`
(2026-11-11), with the vendor's branding removed and eleven skills left out
(listed below). The MIT
terms and the copyright holder are in the
[`LICENSE`](../../../.github/skills/marketing/seo/LICENSE) beside them: it is
the only place the notice lives — no `SKILL.md` carries a copyright line — so
it travels with the directory and a skill moved out of it on its own leaves the
notice behind. Keep edits minimal so the next sync is a diff
(`git diff` against a fresh clone of the upstream repo at the new commit), and
update the commit above when you sync. Seven of them form the content pipeline; each `SKILL.md` is the
contract for its step: what it needs, the steps, what it hands back, when it
stops and flags. Run them in this order; each one's output is the next one's
input.

| Step      | Skill                      | Reads                                            | Writes                                    |
| --------- | -------------------------- | ------------------------------------------------ | ----------------------------------------- |
| Inventory | `site-content-inventory`   | sitemap, the published pages, Search Console     | `inventory.md`                            |
| Research  | `seo-opportunity-research` | inventory, Search Console, DataForSEO, Linear    | `reports/<date>-opportunity-research.md`  |
| Audit     | `seo-performance-audit`    | Search Console (two windows), inventory, changes | `reports/<date>-audit.md`                 |
| Brief     | `seo-content-brief`        | one selected opportunity                         | `briefs/<date>-<issue>-<slug>.md`, also on the DJA issue |
| Write     | `seo-blog-writer`          | the brief                                        | a draft (see "Where a draft goes", below) |
| QA        | `seo-content-qa`           | the draft                                        | a pass/fail with fixes                    |
| Publish   | `cms-publishing-adapter`   | a passed draft                                   | a PR to `1.x`                             |

### Where a draft goes

**Undecided, and the Write and Publish steps wait on it.** The one site this
repo publishes is the Sphinx documentation at `https://djangorocket.com`, built
from `docs/*.rst` and pushed to `gh-pages` on every merge to `main`. It is a
real, indexable surface, so a guide or comparison page *could* live in it as
another `.rst` page — but a documentation tree and a content marketing tree are
not the same thing, and whether this one takes marketing pages is a product
call, not a research finding.

Record the call as a decision in `docs/decisions/` before the first brief:
either marketing pages join the docs tree under a section of their own, or they
go to a separate site and this directory briefs for that instead. Until then
the first four steps are the ones that run, and a brief whose target page has
nowhere to live is filed as `needs:decision` rather than handed to the writer.

### Closing a task

No step is finished when its PR is open. Every task — a research run, a brief,
a draft, a QA pass, a published PR, a technical fix — ends by asking, in these
words:

> What is the next step after we merge this? Don't we have to run any new
> task, or do we have any sub-issues for this? File the issues.

Answer it in writing before calling the work done, covering the three things it
asks for:

- **The next step.** Which skill or runbook the output feeds — the pipeline
  table above is the default: a brief feeds the writer, a passed draft feeds
  the publisher — and what only the merge can settle: a sitemap or indexing
  re-check, a measurement window, or nothing.
- **The new tasks.** Whether the change invalidates something already written:
  the inventory row, the competitor sets below, a sibling page that now
  cannibalizes the new one, the report whose recommendation this answered.
- **The sub-issues.** Every follow-up the work produced, filed as a sub-issue
  of the issue being worked, before the task is closed. An unfiled follow-up is
  a finding thrown away; "we'll remember" is how it gets lost.

File them in Linear **team Django Rocket (key `DJA`)**. The workspace holds
unrelated teams and no Django Rocket issue ever belongs to one of them. Each
sub-issue carries the `seo` label, `source:agent` when an agent filed it, a
link to the report or brief that produced it, `blocked by` whatever it waits
on, and `needs:decision` in place of a brief when it needs a product call.

Then **comment the answer on the original task's own issue** — always, even when
the work shipped clean and nothing was filed. One comment: what shipped and
where (PR, branch, committed files), what is verified, what the next step is,
every sub-issue by identifier, and what was deliberately not done. The chat and
the PR body are not where the next run looks; the issue is. Nothing to file is a
valid answer, but it is a stated one: the comment says "no follow-ups" rather
than leaving the question unanswered.

### The supporting skills

The other thirty-two run when their trigger appears, not on a schedule. Each
one routes to its neighbours by name in its "Don't use this for" and "Next
step" sections, so invoke them by the names below.

- **Technical state of a site:** `technical-seo-audit`, `xml-sitemap-check`,
  `schema-markup`, `image-seo`, `internal-linking-plan`,
  `seo-change-monitor` (baseline the key URLs before a deploy),
  `hreflang-international` (refuses to run before a locale decision exists).
- **What to write and where:** `seo-strategy-plan`, `topic-cluster-map`,
  `search-intent-match`, `comparison-page-writer`, `landing-page-writer`,
  `on-page-seo-review`, `title-meta-ctr`, `page-to-social-posts`.
- **Answer engines:** `ai-prompt-research`, `dataforseo-ai-tracker`,
  `ai-search-visibility`, `ai-citable-pages`, `ai-agent-readiness`,
  `ai-brand-facts`, `ai-traffic-analytics`, `google-ai-overviews-audit`,
  `query-fan-out-coverage`, `reviews-for-ai-answers`.
- **Off-site:** `backlink-profile-review`, `best-of-list-inclusion`,
  `parasite-seo-plan`, `reddit-quora-answers`, `sponsored-placement-vetting`,
  `eeat-trust-review`.
- **Needs data the project does not have yet:**
  `keyword-cannibalization-check` and `title-meta-ctr` have impression floors,
  `ai-traffic-analytics` needs analytics, and every Search Console step needs a
  verified property. Check the floor in the skill before running it; a run
  under it reports noise as a finding.

Upstream ships eleven more that were deliberately not vendored because they
don't apply: `seo-start-here` (this README is the router),
`site-migration-check`, `programmatic-seo-plan`, `linkedin-for-ai-search`,
`chatgpt-business-profile`, `local-seo-audit`, `local-ai-visibility`,
`ecommerce-seo-audit`, `ai-shopping-visibility`, `youtube-for-ai-answers`,
`posthog-change-impact`. The routes to them were scrubbed from the kept skills,
so a sync from upstream must redo that.

Runbooks, one per step as they get written:

- [Setup](setup.md): one-time access to Search Console and DataForSEO; Semrush is optional

## Standing context

The facts the skills ask for, answered once, so a step does not have to
rediscover them. **This section is a stub: fill a line in before the first run
that needs it, and date it.** A blank left blank is a question every report
re-asks; a stale line here is repeated into every report.

### Site

- Canonical origin is `https://djangorocket.com` — the Sphinx documentation on
  GitHub Pages, served from the `gh-pages` branch, built and force-pushed by
  `.github/workflows/docs.yml` on every merge to `main`. It is the only site.
  Confirm the trailing-slash and case behaviour against the live host before
  quoting URLs in a report; Pages, not nginx, decides it here.
- The other two public surfaces are **not** sites and are inventoried as
  off-site assets, not pages: the PyPI project page for `djrocket`, whose body
  is `README.md`, and the GitHub repository.
- **There is no `sitemap.xml` and no `robots.txt`.** Sphinx with the `furo`
  theme generates neither, and nothing in the deploy workflow adds them, so a
  skill that starts from the sitemap has nothing to read: give it the page list
  from `docs/index.rst`'s toctree instead, and treat "ship a sitemap" as a
  finding in its own right.
- A page's URL is its source file's name: `development.rst` is
  `/development.html`. Renaming an `.rst` file changes a live URL with no
  redirect, because `force_orphan: true` replaces the branch wholesale.
- Search Console property: _not verified yet_. [Setup](setup.md) is the one-time
  procedure; until it is done, every Search Console step stops.

### Published surface

| Section    | Paths                            | Intent        | Notes                                                        |
| ---------- | -------------------------------- | ------------- | ------------------------------------------------------------ |
| Docs       | `/`, `/development.html`, `/initial-project-structure.html`, `/changelog.html` | informational | Four pages, from `docs/*.rst`. The whole site today.         |
| PyPI       | `pypi.org/project/djrocket/`     | commercial    | Off-site; its body is `README.md`. Not a page we can tune.   |
| Repository | `github.com/ernestofgonzalez/djangorocket` | navigational | Off-site. Ranks for the brand term; the README is its title. |

Re-run `site-content-inventory` after the first content decision — this table
is the whole surface only while the docs tree is the whole site.

### Product

- Django Rocket is a Django SaaS boilerplate generated with Cookiecutter,
  distributed on PyPI as `djrocket` and used through `djangorocket init` and
  `djangorocket add`. The audience searching for it is developers starting a
  Django project, not end users of the apps it generates.
- The competition for that audience is the other Django starters and SaaS
  boilerplates, and the "how do I start a Django project with X" queries the
  documentation can answer. **Name the specific competitor set here before the
  first research run** — the skills report against it, and an unnamed set means
  each run invents its own.
- Research location and language: _decide and record_. English first is the
  obvious default for a developer tool; say so here once it is a decision
  rather than an assumption.

### Conversion

What a visit should turn into, and which pages should receive internal links.
For a package the conversion is an install or a first project, not a signup:
_record the target pages once a content surface exists_.
