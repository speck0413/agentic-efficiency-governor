---
name: preflight-context-packet
description: Prepare a small, verified context packet before model work starts. Use for large files, repeated revisions, deterministic extraction, accepted-result reuse, per-job token measurement, or tool-heavy tasks where unnecessary context would be costly.
---

# Preflight Context Packet

Use deterministic local work before asking a model to read, extract, calculate, or regenerate.

## Workflow

1. For a large source, run `scripts/select_passages.py` with exact search terms. Send only the resulting bounded passages; expand one window at a time if they are insufficient.
2. When a result has been explicitly accepted, record it with `scripts/accepted_result.py record`. Before regenerating, use `lookup`; reuse only an exact request-and-source match.
3. For repeatable exact work, express the local operation in a JSON recipe and run `scripts/run_recipe.py`. It supports bounded passage selection and JSON field extraction; it never runs arbitrary shell commands.
4. If the task is medium or large, record actual available input, cached/reused input, output, call, retry, and human-repair values with `scripts/measure_job.py`. Unknown values remain unknown; never invent them.

## Context and Tool Rules

- Edit/rewind a mistaken request instead of stacking a correction when the branch has no retained value.
- Start a clean task when the job changes. Carry forward the approved result and concise handoff, not the discarded argument.
- If the runtime supports deferred tool loading or tool search, use it for a large tool catalog. Otherwise, call only tools required by the current task and keep their output bounded.
- This skill cannot shrink the model call that loaded it. It prepares later work; a host-level gateway is required for true pre-call interception.

## Consent and Safety

- Recording an accepted result is an explicit user action. Store it locally under a user- or project-selected state directory, never in a shared repository by default.
- Do not reuse approximate matches, stale source hashes, or unaccepted drafts.
- Do not install gateways, provider adapters, credentials, or billing configuration without a separately reviewed proposal and explicit approval.

## Resources

- [packet-contract.md](references/packet-contract.md) defines result states and measurement fields.
- `select_passages.py` creates a bounded, read-only source packet.
- `accepted_result.py` records or returns exact accepted results.
- `run_recipe.py` runs a limited deterministic recipe.
- `measure_job.py` records local, per-job measurements.

