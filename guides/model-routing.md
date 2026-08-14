# Consent-first model routing

The agent should teach model selection at the moment it matters, without silently changing a user's active model.

## The rule

For medium or large work, the agent recommends the lowest capable route, explains why in one sentence, and asks the user to choose before expensive work begins. For small work, it proceeds without interruption.

The agent must not switch the primary model itself. The user can keep the selected route or choose the recommendation. At a milestone, the agent may explain why the current route appears insufficient or excessive and ask again.

## Tiers

| Tier | Typical work |
|---|---|
| Mechanical | repeatable search, extraction, formatting, and narrow checks |
| Standard | normal implementation, investigation, and validation |
| Difficult | architecture, ambiguity, security, and hard debugging |
| Exceptional | quality-critical work where extra reasoning has a clear expected benefit |

Use platform-specific worker definitions to keep routine exploration and processing on an efficient tier, while reserving premium reasoning for bounded difficult work or final review. Do not delegate a tiny task solely to change models.

## What users see

```text
Recommended route: Standard / medium
Why: This is a focused implementation with normal validation.
Alternative: Difficult / high if the first inspection finds cross-system ambiguity.
Proceed with Standard, or keep your selected route?
```

That is the entire lesson. Over time, users see the same vocabulary connected to real task shapes and outcomes.

## Safeguards

- A manually selected model remains authoritative for that task.
- Maximum-compute modes require explicit current-task authorization.
- Recommendations never apply themselves.
- Weekly reports measure route outcomes and may propose policy changes, but never make them.
