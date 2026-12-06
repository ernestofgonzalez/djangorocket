Turn human corrections into standing rules. Never change code.
 1. Linear, team DJA: issues with "teach"; plus "reverted" or "wont-fix" closed in the last 14 days.
 2. For each: read the issue, all human comments, the agent's comments, the PR. Extract the general rule, not the specific case.
 3. Place it: docs/agents/{designer,coder,reviewer}.md if it changes agent behaviour; docs/decisions/<date>-<slug>.md if it's a product decision (context, decision, who, date, issue link). Tighten an existing rule rather than duplicate; delete rules a newer one contradicts. One or two sentences each.
 4. One branch claude/learning-<date>, one PR to 1.x: "learning: <N> corrections <range>", body one line per correction with issue link and file.
 5. Comment the PR link on each "teach" issue and remove "teach". Leave "reverted"/"wont-fix" alone.
 Ambiguous or two humans disagree → leave it out, list under "Needs a decision" in the PR, add "needs:decision" to the issue.
