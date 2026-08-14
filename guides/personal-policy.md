# Create a personal agent policy

A personal policy is a short set of durable defaults that follows you across projects. It should reduce repeated decisions without granting the agent standing permission to make consequential changes.

Use three layers:

1. **Public skill:** generic execution and review methods that are safe to share.
2. **Private personal policy:** your privacy choices, approval boundaries, budgets, and preferences.
3. **Project policy:** repository-specific commands, architecture, hardware constraints, and acceptance tests.

Do not put secrets, customer names, temporary workarounds, or long project manuals in a global policy.

## Path A: New AI agent users

Start with [the conservative template](../templates/personal-policy.md). Answer these questions in plain language:

1. What may the agent inspect without asking?
2. What must it ask before changing?
3. What information must remain local or anonymized?
4. When should it stop, summarize, or request direction?
5. What evidence proves that work is complete?
6. How often should it review efficiency?

Good initial defaults are:

- read-only inspection is allowed within the task's stated scope;
- external messages, publishing, purchases, deletion, permissions, schedules, and standing policy changes require approval;
- use one agent until independent parallel work is clearly useful;
- use text and deterministic reports before screenshots or large binary evidence;
- cap retries and escalate repeated failures;
- validate the smallest thing that proves the requested outcome;
- keep recommendations advisory.

Install the draft as a private profile only after reviewing its complete diff. Use it for four weeks before tightening model, context, or concurrency thresholds.

## Path B: Experienced users

Tune policy from evidence rather than frustration from one unusually expensive task:

1. Collect two to four weeks of metadata-only baselines.
2. Measure context growth, compactions, model mix, concurrency, retries, tool volume, and validation yield.
3. Identify patterns recurring in at least two review periods or three independent tasks.
4. Change one policy variable at a time.
5. Define the expected effect and rollback condition before applying the change.
6. Review weekly for operations, monthly for trends, and quarterly for structural simplification.

Useful optimization targets include cost per verified milestone, retries before escalation, evidence volume per decision, time spent with multiple heavyweight agents, and repeated re-reading after compaction. Raw token count alone does not show whether a task produced durable value.

## Drafting interview

Ask an agent to conduct this interview in read-only mode:

```text
Help me draft a private personal policy for Codex and Claude.

First inspect only the policy files, installed skill locations, and aggregate metadata I explicitly authorize. Do not read conversation content.

Interview me about privacy, approval boundaries, model effort, context limits, delegation, retries, validation, hardware/text-first work, scheduling, and usage reserve. Explain unfamiliar terms briefly.

Then show:
1. the proposed policy in plain language;
2. the exact files and locations it would affect;
3. a diff against my current policy;
4. risks, tradeoffs, and rollback steps.

Do not change any file, setting, permission, skill, automation, or schedule until I explicitly approve the exact diff.
```

Long-term users may add a second consent gate: after the metadata review, ask whether a small, local, anonymized sample of conversation content may be inspected. Content access should never be implied by installing the policy.

## Evaluate the draft

A useful global rule should be:

- durable across many projects;
- short enough to remain cheap in every task;
- observable, so a review can tell whether it worked;
- reversible;
- free of secrets and personal project details;
- compatible with stricter project rules;
- explicit about when user approval is required.

Remove rules that merely restate ordinary competence. Move detailed workflows into skills and project-specific facts into repository instructions.

## Improve without silent drift

The weekly report may propose policy changes, but it must not apply them. For every proposal, record:

- evidence and date range;
- exact diff;
- expected benefit;
- possible downside;
- evaluation date;
- rollback instruction.

If the evidence does not improve after the evaluation period, revert or revise the rule. A quarterly review should also delete obsolete rules; policy accumulation is itself a context cost.
