---
name: review-agentic-efficiency
description: Produce privacy-aware weekly, monthly, or quarterly reports about local agent usage, context growth, caching, compactions, concurrency, tool activity, validation, retries, and recurring inefficiency patterns. Use for scheduled efficiency loopbacks, usage audits, plan-depletion analysis, trend reviews, or recommendations for improving agent workflows. Reports are advisory and must never change policy or configuration automatically.
---

# Review Agentic Efficiency

Measure verified outcomes and recurring execution patterns without turning private conversations into a new data leak.

## Collect

1. Confirm the approved history scope. Default to metadata and aggregate usage only.
2. Do not read prompt or response content unless the user has explicitly enabled content review in the personal policy.
3. Run `scripts/collect_usage.py --days DAYS --write-snapshot` to collect local Codex and Claude metadata when available.
4. Keep raw logs local. Never upload or quote conversation content by default.
5. Redact project names and absolute paths from reports unless the user asks for attribution.

## Analyze

For a weekly review, compare the latest seven days with the prior available week. Examine:

- model and reasoning posture;
- input, cached input, output, and reasoning activity;
- context growth and compactions;
- task and tool-call counts;
- concurrency and delegated work when observable;
- retry or failure-loop signals when observable;
- validation activity and verified outcomes when recorded.

Label a pattern recurring only when it appears in at least three observations or two consecutive weekly reviews. Distinguish measured facts, heuristics, and unknowns.

On the first weekly review of a month, include an eight-week trend section. On the first weekly review of a quarter, include a thirteen-week structural review. Use [report-contract.md](references/report-contract.md).

## Recommend, Never Apply

- Rank advice by expected impact, confidence, and effort.
- Separate workflow changes, model changes, context changes, and tooling changes.
- Present proposed policy or automation edits as a reviewable change set.
- Ask the user before modifying any skill, global profile, threshold, automation, permission, retention setting, or report schedule.
- Record the user's accepted or rejected decisions only after approval.

