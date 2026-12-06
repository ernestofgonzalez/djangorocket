One file per product decision: context, decision, who, date, issue link.

Name it `<date>-<slug>.md` (`2026-12-06-components-render-into-templates-ui.md`).
The weekly learning agent writes most of these from issues labelled `teach`,
`reverted` or `wont-fix`; anyone can add one by hand. Agents read this
directory before asking a product question, so a decision recorded here is one
that never gets asked again.

A decision belongs here when it would otherwise live only in a pull request
thread or in someone's head: the shape of a generated project, what a CLI
command is allowed to touch, which Django or Python versions are supported,
what ships in a template and what a user is expected to write themselves. Keep
each file short — the context that made the call, the call, and what it rules
out.
