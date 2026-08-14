# Consent-first model routing

The agent should teach model selection at the moment it matters, without silently changing a user's active model.

## The rule

For medium or large work, the agent recommends the lowest capable route. If it already matches the current selected route, it states the match and proceeds. If it differs, it explains why in one sentence and asks the user to choose before expensive work begins. For small work, it proceeds without interruption.

The agent must not switch the primary model itself. The user can keep the selected route or choose the recommendation. At a milestone, the agent may explain why the current route appears insufficient or excessive and ask again only when material evidence changed.

## Tiers

| Tier | Typical work |
|---|---|
| Mechanical | repeatable search, extraction, formatting, and narrow checks |
| Standard | normal implementation, investigation, and validation |
| Difficult | architecture, ambiguity, security, and hard debugging |
| Exceptional | quality-critical work where extra reasoning has a clear expected benefit |

Use platform-specific worker definitions to keep routine exploration and processing on an efficient tier, while reserving premium reasoning for bounded difficult work or final review. Do not delegate a tiny task solely to change models.

## What users see

When the environment offers a native decision picker, use it and put the recommended route first. When it does not, use one compact text prompt:

```text
Recommended route: Standard / medium — focused implementation with normal validation.
Keep your current route, choose the recommendation, or provide different direction.
```

That is the entire lesson. Over time, users see the same vocabulary connected to real task shapes and outcomes.

## Safeguards

- A manually selected model remains authoritative for that task.
- Do not ask again after a choice unless the route, scope, or material evidence changes; then continue every safe action without redundant confirmation.
- Maximum-compute modes require explicit current-task authorization.
- Recommendations never apply themselves.
- Weekly reports measure route outcomes and may propose policy changes, but never make them.
