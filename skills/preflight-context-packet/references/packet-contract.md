# Context Packet Contract

Mark every source-derived item as one of: `exact` (deterministic result), `selected` (bounded source passage), `inference` (model or human judgment), or `unknown`.

An accepted-result lookup succeeds only when all of these match exactly: request hash, ordered source paths, source hashes, and the stored acceptance record. A changed source requires a fresh result.

Per-job measurement fields are optional and additive: `fresh_input_tokens`, `reused_input_tokens`, `cached_input_tokens`, `output_tokens`, `model_calls`, `retries`, and `human_repair_minutes`. Record unavailable values as null. Compare complete accepted jobs, not a selectively cheap call.

