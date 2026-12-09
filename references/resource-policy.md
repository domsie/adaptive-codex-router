# Opt-in resource awareness

Default: OFF. `limits=on` explicitly opts in for the task/session; a trusted global personal configuration may opt in persistently. `limits=off` disables it. Profiles do not implicitly enable account reads.

If enabled, use current trusted active-client data, e.g. a native usage tool or already exposed authorized read-only App Server `account/rateLimits/read`. Otherwise accept a user-supplied percentage or current UI value with source/time. Never read credentials, scrape private session files, start another authenticated runtime or guess limits. Treat a stale, unscoped, unavailable, malformed or conflicting snapshot as UNKNOWN. For multiple applicable windows, use the highest verified used percentage, noting which windows are relevant; do not assume unrelated quotas are interchangeable. Percentages mean consumed, not remaining. Do not persist raw quota/account data or expose it in external reports.

| Status | Used percentage | Action |
| --- | --- | --- |
| OFF | not read | Standard task-fit routing. |
| UNKNOWN | unavailable | Standard task-fit routing; report unknown only if relevant. |
| NORMAL | below 60 | Normal execution. |
| CONSERVE | 60 to below 85 | Prefer compact evidence, shared source pointers, avoid optional duplicate scans/reviews. |
| CRITICAL | 85 to below 100 | Prefer serial essential tasks, checkpoint partial results, avoid nonessential fan-out and speculative work. |
| EXHAUSTED | 100 or actual hard limit | Do not bypass the limit. Use available safe work only; if necessary operation is blocked, report incomplete status. |

Thresholds are policy defaults, not OpenAI's official thresholds. Never use the percentage as a reason to downgrade below the quality floor or omit mandatory tests, human gates, or independent verification. A high-capability model is still appropriate if the task requires it and it can run. When no required capability is accessible, be explicit rather than presenting a weaker answer as verified. Do not initiate purchases, use resets, rotate accounts or switch billing. Do not infer a separate model's availability from a shared limit. Only claim resource savings after comparable measured end-to-end trials.

Official protocol reference: https://developers.openai.com/codex/app-server (availability varies by client and runtime). There is no bundled live polling daemon or separate API integration in v0.1.
