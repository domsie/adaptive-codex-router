# Model and capability resolution

## Establish what is available

Use the active client's exposed model/collaboration catalog and actual native delegation schema. If a documented, authorized read-only App Server connection is already exposed in the active environment, `model/list` can supply model IDs, modalities and supported reasoning efforts. An App Server elsewhere is not proof of availability in this session. A public model page is documentation, not proof of account entitlement. Do not launch an external runtime, read auth files, use an API key, or invent an endpoint to obtain a catalog.

Use the OpenAI provider only: verify the current provider or the returned provider identity from trusted runtime evidence. Never route via third-party providers, even if a model label resembles an OpenAI product. Never infer speed, subscription multipliers or quality from a name alone. Consult the current official model guide where available. Family labels (Astra / Sol / Luna, or their successors) are only hints: consider actual task suitability, model capabilities, reasoning levels, modalities and tool support. Use a newer verified equivalent if appropriate; do not hardcode a retired model.

Selection order:

1. Explicit user-required model, exact ID and supported effort, if available and suitable. If unavailable, do not silently substitute. Present a safe alternative or partial result.
2. For autonomous routing, the best fit at or above the quality floor from the active verified catalog. Favor a capable root over redundant delegation.
3. If the tool supports exact model and reasoning override, pass only supported parameters. If only named custom agents are supported, use a configured agent whose effective model/effort and provider are verified. No generated or assumed configuration is evidence of an actual launch.
4. If override is unsupported but native delegation exists, use inherited model only when suitability is established. Mark exact model/effort unknown if not visible; never imply an override. If required model or independence is impossible, stop that gate and report it.
5. If delegation is unavailable, continue directly where root is suitable and delegation optional; otherwise return partial work and the missing capability.

Prefer medium or high effort for STANDARD as supported; use high or extra-high for complex DEEP tasks when supported and justified. FAST effort follows task fit (a small model with high effort may be less efficient than a larger model with medium effort). Use only levels exposed for the chosen model; do not fabricate an unsupported level. For REVIEW use the strongest appropriate available reasoning where consequences justify it, independent context and evidence. Do not assume a different model is required for independence unless a governing workflow says so; a distinct agent run is required.

## Evidence record

Keep it brief and local to the task: model source (active tool/catalog, verified installed agent, or inherited), model ID if known, selected effort if known, requested override, observed execution metadata, modality/tool constraints and fallback reason. Distinguish planned/requested from runtime-confirmed. If a launch returns a model mismatch or unsupported effort, inspect the actual state and replan; avoid silent fallback on mandatory requirements.

Official reference (verify against installed version): https://developers.openai.com/codex/subagents and https://developers.openai.com/codex/app-server.
