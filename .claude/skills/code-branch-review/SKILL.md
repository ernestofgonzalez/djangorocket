---
name: code-branch-review
description: Review the current branch against a base branch (default 1.x) and write a plans/<latest-commit-hash>-review.md file. Use when asked to review the branch, write a branch review, or produce PR review notes as a markdown file.
argument-hint: "[base-branch]"
disable-model-invocation: true
---

Review the current git branch against the base branch `$ARGUMENTS` (if no base branch was given, use `1.x`) and write the results to `plans/<latest-commit-hash>-review.md`.

## Rules
- Don't commit, push, or change any source files. The only file you create or edit is the review markdown.
- Work out the facts from git, the code, `pytest`, `flake8` and `djlint`. Don't guess.

## Steps
1. Gather the diff:
   - `git branch --show-current`
   - `git log --oneline <base>..HEAD`
   - `git diff --name-status -M <base>...HEAD`
   - `git diff -M <base>...HEAD`
   Always use `-M` so renamed files show as renames, the way GitHub shows them.
2. For files that were deleted and replaced, or split into new modules or helpers, compare the old version (`git show <base>:<path>`) with the new code. Check, line by line, that each branch, early return, exception path, default argument and side effect still behaves the same.
3. Run the checks that apply to what the branch touched. Report only failures in files this branch changed, and say which failures were already on the base branch:
   - Python under `djangorocket/`, `tools/` or `tests/`: `make test` (fast; e2e is skipped), `flake8 <changed paths>`, `isort --check-only <changed paths>`, `black --check <changed paths>`.
   - Anything under `djangorocket/templates/`: `make linttemplates`, and `make ziptemplates` if a shipped template changed, because `djangorocket add` renders the zips, not the directories — a template edit that isn't zipped is invisible to a generated project.
   - A change to the generated project's own code, settings or Makefile: `make test-e2e`, which bakes the template and boots it. Say so if you skipped it and why.
4. Check anything that could change behaviour in a *generated* project, not just in this repo: renamed or removed cookiecutter variables, a `{{ cookiecutter.* }}` reference with no matching key in `cookiecutter.json`, changed template paths, a new runtime dependency missing from `requirements/`, a settings default that silently changes, Django template tags that no longer load, and `except`/`if` branches that now swallow an error.
5. Before suggesting a fix, check the code it depends on (callers, the CLI entry points in `djangorocket/cli.py`, what `setup.py` packages, what `MANIFEST.in` ships) so the fix is correct.

## Output format (`plans/<latest-commit-hash>-review.md`)
Start with a title, `# <BRANCH> Review — \`<branch>\` vs \`<base>\``, then a one-line scope summary and the directory the commands assume.

Group issues under these headings, numbered across the whole file:
- **Must fix**: broken behaviour, a template that no longer bakes, or new lint/test failures
- **Should fix**: real bugs, including ones the branch now hides, or unnecessary work
- **Behaviour changes to confirm are intended**
- **Minor**: style, naming, typing
- **Checked and fine (no action)**: short bullet list of things you checked that need no change

Each issue must have these parts:
1. `### N. <short title>`
2. `**File:**` the repo-relative path
3. `**Highlight in PR:**` exactly one line or range, as a link relative to the `plans/` folder (e.g. `[cli.py#L10-L12](../djangorocket/cli.py#L10-L12)`).
   - The line must be one you can comment on in the GitHub PR, meaning it's inside a diff section. Check this with `git diff -M <base>...HEAD -- <old-path> <new-path> | grep '^@@'`.
   - If the file was renamed without changes, there are no lines to comment on. Say so and suggest a file-level comment.
   - If the problem line is outside the diff, highlight the nearest related changed lines and mention the real line in the text.
   - Template paths contain spaces and braces (`{{ cookiecutter.project_dirname }}`); URL-encode them in the link and quote them in any command.
4. A short explanation of the problem, and whether it was already on the base branch.
5. `**Verification**`: concrete steps to reproduce, with before-fix and after-fix results.
   - Say what controls whether the code path runs at all: a CLI flag, a cookiecutter answer, a Django setting, an environment variable, or which command reaches it.
   - If a code path can't be reached from the repo's own tests, give the `make playground` steps that reach it in a baked project, and say to delete the playground afterwards.
   - Prefer commands (`pytest -k`, `flake8`, `black --check`, `djlint --lint`) where they apply.
6. `**Suggested fix**`: a minimal code snippet. For behaviour changes, give both options: keep it, or restore the old behaviour.

Keep the writing short and direct. No emojis.

When you're done, reply with a brief summary: how many issues, grouped by heading, and the path of the file you wrote.
