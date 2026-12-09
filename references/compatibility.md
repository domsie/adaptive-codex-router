# Client compatibility and verification

Designed for native local Codex Desktop, VS Code IDE extension and CLI with shared user skill discovery (`$HOME/.agents/skills`). Windows and WSL may have separate homes/configs. Client-specific model catalogs, tool schemas, agent support and account entitlements may differ. Restart/reload and confirm discovery in each client; do not assume one successful client proves another. See https://developers.openai.com/codex/skills and https://developers.openai.com/codex/subagents.

## Read-only plan-only diagnostic

Prompt: `Use $adaptive-codex-router in plan-only mode. Inspect the active client's available native delegation capabilities and verified model/effort options. Route a typo, a coupled architecture change, two independent review scopes and a mandatory independent security review. Keep limits off. Do not spawn, modify files, access account quotas or use an external runtime. Separate observed facts from unknowns.`

Then use a safe disposable repo and execute: direct typo, bounded specialist task, non-overlapping parallel review, required distinct security review, unavailable-model and missing-catalog fallbacks. Inspect actual child metadata and diffs; requested overrides are not proof. Repeat with `limits=on` only if desired. A manually provided 95% consumed value must preserve mandatory checks and quality. Test an existing QRSPI workflow's gates without modifying that skill.

## Evaluation

Run `python -m unittest discover -s evals -v` from the package root (Python 3.10+). The deterministic fixtures exercise the policy oracle and not live model behavior. See `evals/README.md` for end-to-end acceptance and benchmark guidance. The skill remains usable without Python. Do not report a live success from an offline regression test.
