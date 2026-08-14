---
name: govern-agentic-work
description: Plan and execute long-running, multi-step, delegated, tool-heavy, context-heavy, or autonomous work with bounded model effort, context, concurrency, retries, validation, and user-approved changes. Use when a task may span milestones, consume substantial model allowance, require multiple agents or tools, approach context limits, or show repeated failures, stale context, excessive evidence, or spiraling cost. Do not use for simple questions, small edits, or one targeted command.
---

# Govern Agentic Work

Preserve outcome quality by budgeting execution instead of maximizing effort everywhere.

## Preflight

1. Classify the task as small, medium, or large.
   - Small: one focused change. Stay single-agent and use targeted validation.
   - Medium: one milestone with several changes. Declare a stop condition.
   - Large: multiple milestones, broad uncertainty, likely context growth, or expensive verification. Chain fresh sessions by milestone.
2. State a compact budget before medium or large work: model posture, worker count, current milestone, validation tier, evidence limit, and stop condition.
3. Classify the needed model route using [model-routing.md](references/model-routing.md). If the current selected route already matches the recommendation, state the match and proceed without asking. Otherwise, before medium or large work, recommend the lowest capable route and wait for the user's choice. Do not change the primary model yourself. Use a native decision picker when the runtime exposes one; otherwise ask one concise text question with the recommended route first, then pause only when the choice is material.
4. Use the least expensive capable model and reasoning level. Reserve maximum-capability reasoning for ambiguity, consequential decisions, and final review.
5. Identify changes that require user approval under [consent-boundaries.md](references/consent-boundaries.md).
6. Apply the defaults in [default-policy.md](references/default-policy.md) unless a user or organization policy overrides them.

## Execute

- Default to one worker. Delegate only independent work that reduces elapsed time or isolates noisy investigation.
- Give each delegated worker one deliverable, a compact evidence contract, and a stopping condition. Prevent recursive delegation.
- Read the smallest relevant file set. Filter command output and save full logs outside conversation context.
- Prefer structured text, diffs, counts, reports, and machine-readable artifacts over screenshots or pasted files.
- Make the smallest reversible change that satisfies the requested outcome. Preserve unrelated user work; do not add cleanup, reformatting, regeneration, or adjacent improvements unless they are necessary evidence-backed scope expansion.
- Before consuming an image, state the question it answers and why text or structured data cannot answer it. Use the smallest useful crop and detail level.
- Separate discovery, decision, implementation, and verification when work is large. Start fresh context at milestone boundaries.
- Edit or rewind a mistaken request instead of appending a correction when the rejected branch has no retained value. Start a clean task when work changes; carry only the accepted result and concise handoff.
- For large sources, repeated revisions, or exact repeatable work, use `preflight-context-packet` to select passages, reuse exact accepted results, run deterministic recipes, and record available complete-job measurements.
- Use deferred tool loading or tool search when the runtime exposes it and the catalog is large. Otherwise load/call only tools required by the task and keep results bounded.

## Validate

- Run the narrowest relevant check during iteration.
- Run subsystem validation when a feature is complete.
- Run the full suite once at a milestone boundary.
- Run packaging, manufacturing, signing, publishing, or release checks only for an approved release candidate.
- Batch minor edits before expensive regeneration.

## Circuit Breakers

- Stop after two attempts fail for the same underlying reason. Summarize evidence and change strategy or consult the user.
- Stop when work expands materially beyond the current milestone.
- At the first compaction or clear loss of focus, finish the current safe action and create a concise handoff. Ask before continuing a large phase in degraded context.
- Do not begin another heavyweight task when one is already active unless the concurrency budget explicitly allows it.
- Never apply recommendations from an efficiency review automatically.
- Reassess model fit only at a milestone or after material evidence changes. Explain the reason and ask before recommending a different primary route.
- Do not repeat a route question unless the selected route, scope, or material evidence has changed. After the user chooses, take every safe next action without another confirmation loop.

## Handoff

For each large milestone, record only:

- completed outcome;
- decisions and evidence;
- files or systems changed;
- validation performed;
- unresolved risks;
- exact next milestone.

Keep the handoff small enough for a fresh agent to continue without the transcript.
