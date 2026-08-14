# Default Policy

Use these as conservative defaults, not immutable rules.

| Control | Default | Escalation |
|---|---|---|
| Worker count | One | Two bounded workers when streams are independent |
| Recursive delegation | Disabled | User or organization must explicitly authorize |
| Maximum-compute mode | Disabled | User must explicitly authorize |
| Model routing | Recommend before medium/large work | User chooses primary route; workers may be pinned lower or higher |
| Tool output in context | Summaries, normally under 200 lines | Save full logs and cite their path |
| Visual evidence | None during routine iteration | Small crop for a declared spatial question |
| Retry limit | Two attempts for one cause | Change strategy or consult the user |
| Change scope | Smallest reversible necessary change | Explain any additional file, object, setting, or artifact touched |
| Context compaction | Handoff boundary | Continue only after a deliberate decision |
| Validation | Targeted, then subsystem | Full suite at milestone or release boundary |

When a provider exposes usage limits, record an observed snapshot before large work. Warn when the remaining allowance is low, but do not treat an estimate as an entitlement guarantee.
