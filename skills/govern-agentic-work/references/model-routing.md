# Model Routing

Classify a task before medium or large work. This is a recommendation and teaching moment, not an automatic model change.

| Route | Use for | Effort |
|---|---|---|
| Mechanical | clear, repeatable extraction, search, formatting, or checks | low |
| Standard | focused implementation, investigation, and normal validation | medium |
| Difficult | ambiguity, architecture, hard debugging, security, or consequential review | high or xhigh |
| Exceptional | a quality-critical problem with clear evidence that extra reasoning is warranted | max or Ultra |

If the current selected route already matches the recommended route, do not interrupt. State the match and proceed:

```text
Recommended route: Standard / medium — matches current configuration; proceeding.
```

Only when the recommendation differs, show one compact checkpoint before work begins:

```text
Recommended route: [tier / effort]
Why: [one task-specific sentence]
Alternative: [next higher tier] if [specific condition]
Proceed with the recommendation, or keep your selected route?
```

Do not interrupt small tasks. A user-selected model is authoritative for the current task. Do not change the primary model or treat a recommendation as permission to use maximum-compute mode. When the platform supports it, use a named, bounded worker for isolated work at another tier; avoid delegation when its setup cost exceeds the work.
