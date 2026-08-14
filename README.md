# Agentic Efficiency Governor

A portable Agent Skills package for bounded agent execution, privacy-aware efficiency reviews, and text-first KiCad workflows.

## Start here

- New to AI agents: follow [Create a personal policy](guides/personal-policy.md#path-a-new-ai-agent-users) and begin with the conservative starter template.
- Already using agents heavily: follow [Create a personal policy](guides/personal-policy.md#path-b-experienced-users) to tune rules from measured patterns.
- Want a weekly review: see [Schedule efficiency reviews](guides/scheduling.md). Use one scheduler as the report owner, even if you use both Codex and Claude.
- Want cost-aware model choices without memorizing model tiers: see [Consent-first model routing](guides/model-routing.md).
- Need efficient code discovery across languages: see [Code navigation](guides/code-navigation.md) and use the companion setup skill to enable only the language lanes you need.

## Included skills

- `govern-agentic-work`: budgets context, model effort, delegation, retries, consent, and validation.
- `review-agentic-efficiency`: produces advisory weekly and long-term usage reviews from local metadata.
- `design-kicad-text-first`: uses KiCad source files and deterministic reports before visual evidence.
- `code-navigation-text-first`: uses semantic/project relationships, structural search, and bounded source windows before broad text scans.
- `setup-code-navigation`: produces a portable, consent-first plan for enabling language-aware navigation.

The skills follow the Agent Skills directory format and can be installed in any compatible client. Product-specific UI metadata is optional and isolated under each skill's `agents/` directory.

## Install

Preview changes:

```bash
./install.sh
```

Apply them:

```bash
./install.sh --apply
```

The installer links the skills into Codex and Claude user skill directories. It does not install a personal policy or schedule reports.

Windows users can run `install.ps1` in preview mode and pass `-Apply` after reviewing the plan.

## Privacy and control

- Usage collection is metadata-only by default.
- Raw conversations remain local.
- Reports may recommend changes but cannot apply them.
- Global profile, policy, automation, permission, and schedule changes require user approval.

## Personal overlays

Keep personal thresholds, history-consent choices, schedules, and private hardware conventions in a separate private repository. Add this public repository to that profile as a pinned Git submodule.

Use [templates/personal-policy.md](templates/personal-policy.md) as the private overlay's starting point. Keep project-specific commands and constraints in the project's own `AGENTS.md` or `CLAUDE.md`, not in the global policy.

## Inspiration

The package combines concrete execution budgets with the lean, evaluation-first harness posture described by Nate B. Jones' OB1 agentic-harness work. See `NOTICE.md`.
