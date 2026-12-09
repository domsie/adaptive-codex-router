# Evaluation

## Offline policy oracle

Run `python -m unittest discover -s evals -v` from the package root. The fixture assertions cover routing, missing capability, authorization, profile conflicts, required review and opt-in quota handling. The invariant tests compare mandatory quality and review across profiles and quota thresholds. These are unit tests of a deterministic advisory oracle, not tests of Codex following instructions.

The script reads a JSON object on stdin and returns a JSON plan. Inputs are classified/verified facts, not raw natural-language tasks. Defaults are conservative: no delegation authority/tool/verified specialist/reviewer, no limit reads; root assumed suitable for the default simple case (set false if not established). `benefit` is `none|specialist|deep|parallel`; `risk` is `low|medium|high|critical`; `profile` is `AUTO|DIRECT|QUALITY|ECONOMY`; `exact_model_status` is `not_required|verified|unavailable`. For all other inputs and defaults see the small implementation and cases. `root_fit`, `delegate_fit` and `reviewer_available` are verified capability judgments, not flags to grant permissions. `required_approval_missing` and `hard_limit` refer to blocked required execution. The caller must enforce exact model and sandbox capabilities separately. Unknown quota is not a hard limit. Never report `PENDING_EXECUTION_AND_VALIDATION` as completion.

Example (PowerShell):

```powershell
'{"risk":"critical","mandatory_review":true,"delegation_authorized":true,"delegation_available":true,"reviewer_available":true,"limits_enabled":true,"quota_verified":true,"used_percent":95}' | python scripts/route_policy.py
```

## Live client acceptance (not yet run)

In a disposable repository, run the plan-only diagnostic in Desktop, VS Code and CLI. Test native dispatch with an available verified model/effort pair; collect the actual child metadata when observable. Do not equate an echoed plan with dispatch. Check direct fallback, unavailable exact model, denied permissions, mandatory independent review, non-overlapping writes, QRSPI human gate and quota off/on. Use current manually supplied quota values or verified active-client tools; no access to credentials. Simulate low quota rather than intentionally exhausting an account. A distinct actual reviewer must check the candidate, and the root must reconcile evidence. If a capability is unavailable, mark the client/feature not verified rather than passing it.

## A/B benchmark

Use the same client, root model/effort, starting commit, prompt, scope and acceptance criteria for A (no ACR) and B (ACR). Use a fresh session/worktree for each run, alternate order and repeat cases where possible. Measure acceptance pass rate, security findings, independent review completion, regression/rework, end-to-end wall time, actual subagent count, token totals and quota changes only when observable/comparable. Prefer correctness first; report unobservable values as unknown. Compare comparable windows, not API prices against subscription quotas. Do not claim efficiency improvement from offline tests or one run.
