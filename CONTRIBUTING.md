# Contributing

Keep ACR lean, OpenAI-only and quality-first. Preserve required approvals, independent checks and the user's scope. Do not introduce a mandatory external runtime or API billing.

Run `python -m unittest discover -s evals -v` before submitting a change. Add regression cases for policy changes. Clearly distinguish offline tests from live Codex acceptance. Use sanitized examples; do not commit credentials, private prompts or internal project data. Record model/effort capabilities only when verified.

Use a pull request with a concise rationale, changed behavior, tests and remaining limitations.
