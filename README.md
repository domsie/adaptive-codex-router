# Adaptive Codex Router (ACR) v0.1.0

Quality-first, OpenAI-only model and reasoning routing for native Codex. Based on the MIT-licensed [Codex Multi-Model Orchestrator](https://github.com/JashinYang/codex-multi-model-orchestrator); see [NOTICE.md](NOTICE.md).

ACR is a lightweight **instruction skill**, not a replacement model runtime, hard-enforced router, or external service. It selects and dispatches native subagents where supported. It cannot change the active root model by itself. Runtime model overrides and live quota visibility depend on the client and account. No API key, additional dependency, daemon, or permanent service is required for the skill.

## Default behavior

- AUTO, quality-first; simple tasks direct, material specialist/deep work delegated when appropriate; bounded parallelism and independent review as required.
- Model and effort resolved from the active verified environment; OpenAI only; safe direct or inherited fallback where fit is established.
- Limit awareness **OFF**. Explicit `limits=on` only; no quality downgrade or mandatory-check bypass, even at 95% consumed.
- Preserve existing workflows and instructions, including QRSPI gates and `[PRO|DEV|SEC|PM|PRIV]` tags. No recursive orchestration or overlapping writers.

## Install on Windows

Extract the package, or clone this repository after it has been published. From its root, use PowerShell:

```powershell
$src = (Get-Location).Path
if (-not (Test-Path (Join-Path $src 'SKILL.md'))) { throw 'Run from the skill root.' }
$dst = Join-Path $HOME '.agents\skills\adaptive-codex-router'
if (Test-Path $dst) { throw 'Already installed; inspect and back up before updating.' }
New-Item -ItemType Directory -Path $dst -Force | Out-Null
foreach ($item in @('SKILL.md','agents','references','scripts','evals','integration','README.md','LICENSE','NOTICE.md')) {
    Copy-Item -LiteralPath (Join-Path $src $item) -Destination $dst -Recurse -ErrorAction Stop
}
```

This copies files only, not executable installation commands. It does not modify existing Codex config, enable network access, or install a provider. The optional Python oracle and regression tests can be omitted from an installation if not needed (normal routing is instruction-only). Inspect files before installation. If a copy fails, inspect the partial directory before retrying; do not overwrite existing skills. Use the active client's actual configured user skill directory if different. WSL may need its own install.

Reload Codex Desktop and VS Code. Confirm discovery by explicitly calling `$adaptive-codex-router` once. To use it automatically, review and append [integration/AGENTS.addendum.md](integration/AGENTS.addendum.md) to your existing global `AGENTS.md` (normally `$HOME/.codex/AGENTS.md`, or your configured Codex home). Do not replace existing instructions, project gates, mode tags or config. The addendum supplies standing scoped internal delegation authorization; add it only if desired. If native agent tools are disabled by config or policy, respect that. The documented `[agents] enabled` and `max_concurrent_threads_per_session` settings may be inspected; do not overwrite the section or change managed policy. Exact model overrides are resolved dynamically, so no static custom agent profiles are installed by default.

## Usage

```text
Use $adaptive-codex-router in plan-only mode. Inspect available native models, reasoning and delegation; do not spawn or edit.
```

```text
Use $adaptive-codex-router in AUTO mode for this change. Preserve the project's workflow and validation gates.
```

```text
Use $adaptive-codex-router in QUALITY mode, limits=on, for this review.
```

`DIRECT` forbids spawning and must surface conflicts with mandatory independence. `ECONOMY` reduces optional work but does not enable quota reads or lower the quality floor. `limits=off` overrides a persistent opt-in. If live quota data is unavailable, an explicitly provided current consumed percentage can be used; otherwise status is UNKNOWN. No separate live adapter in this version. All user-facing modes are instructions, not new Codex CLI flags.

## Verification

Run `python -m unittest discover -s evals -v` (Python 3.10+, standard library only) from the root to test the optional deterministic oracle. See [references/compatibility.md](references/compatibility.md) and [evals/README.md](evals/README.md) for live client tests and benchmark guidance. Offline tests do not prove that the Codex client will follow every instruction. Confirm actual agent starts and model metadata in each client before using automatic routing in production. No savings claim without measured evidence.

## Layout

- [SKILL.md](SKILL.md): native routing instructions.
- `references/`: routing, capability resolution, optional resource policy, execution contract, compatibility.
- `integration/AGENTS.addendum.md`: opt-in global integration snippet.
- `scripts/route_policy.py`: optional offline deterministic policy oracle for already-classified inputs; not an agent runtime.
- `evals/`: fixture-based regression checks and live-test guide.

License: MIT, upstream notice retained. No private personal/project details or credentials are required by the repository.
