# Routing policy

## Profiles

| Profile | Behavior |
| --- | --- |
| AUTO (default) | Minimize total work subject to quality and task fit. Use the root when suitable; delegate when the incremental value is material. |
| DIRECT | Do not spawn. If independence is mandatory, report the conflict and do not mark the gate complete. |
| QUALITY | Prefer strong reasoning where it materially improves confidence; consider one additional independent review for consequential work. No automatic multi-agent fan-out. |
| ECONOMY | Reduce duplicated reads, optional reviewers, handoff size and speculative exploration. Same mandatory quality floor. No account inspection unless separately enabled. |
| plan-only | Inspect capabilities and describe a possible route. Do not execute, edit or spawn. Can be combined with any profile. |

## Quality floor

Classify risk based on consequences, not on token count. Low: reversible localized tasks with narrow checks. Medium: ordinary code changes or analysis with meaningful test or evidence requirements. High: cross-service coupling, complex migrations, architecture, scientific inference with significant uncertainty, or security investigations. Critical: consequential authentication/authorization, secrets handling, security boundary changes, production integrity, or a governing workflow's explicitly critical task.

- Low: FAST may be adequate for isolated, well-defined work, or use DIRECT if suitable.
- Medium: STANDARD is the normal specialist floor. FAST may do a separately bounded low-risk scan, never the final judgment solely because it is cheaper.
- High/critical: DEEP capability for the consequential reasoning portion; use STANDARD for approved isolated implementation if appropriate. Distinct evidence-led verification for consequential security-sensitive changes and whenever the controlling workflow requires it. Scientific calculations need independent checks where the controlling workflow demands them; otherwise use reproducible computation and targeted review according to stakes.
- Role requirements reflect actual capabilities, not a literal family name. A capable root can satisfy DEEP work directly; an unavailable required independent reviewer cannot be replaced with self-review.
- Do not silently relax quality, acceptance checks, sandbox boundaries or human gates. A user-selected exact model that cannot run is an unmet requirement, not a suggestion.

## Execution decision

1. Establish authorization and scope. Stop only the blocked portion; safe preparatory work may continue. A hard gate blocks final completion, not all reasoning.
2. If plan-only, return the proposed plan with uncertainties; do not dispatch. If DIRECT requested, keep root-only; explicitly report conflicts with mandatory independence or root fitness.
3. If root suitable and task bounded or tightly coupled, use DIRECT (DEEP reasoning on root if necessary). Do not spawn a decision agent just to repeat root reasoning.
4. If root is unsuitable or specialist benefit is material, pick DELEGATE for one unit, DEEP for hard consequential reasoning, or PARALLEL for multiple independent units with disjoint ownership. Do not parallelize overlapping file edits; designate a single writer and use read-only review instead.
5. Enforce mandatory verification regardless of profile, and consider optional independent review for high-risk/QUALITY cases only when it adds concrete value. Use at most two concurrent children ordinarily. For more concurrency justify independence and available capacity; never exceed the runtime limit.
6. Escalate capability or reasoning on evidence of failure, not simply on task duration. One targeted retry/escalation per failed unit before reassessment, no blind retries. Stop dependent work until the prerequisite is satisfied.
7. Complete the controlling workflow's checks and integrate with one owner. Report facts, not planned actions.

Examples: typo -> DIRECT; focused repo scan with benefit -> DELEGATE FAST; coupled MCP authorization design -> DEEP or capable root, distinct verification if required; independent PR review surfaces -> PARALLEL with single integration owner; QRSPI design gate -> preserve gate before implementation; scientific derivation -> strong reasoning and reproducible calculations, independent review if required by controlling workflow.
