#!/usr/bin/env python3
"""Offline policy oracle. No model calls, filesystem writes, quota reads or dispatch.

The caller supplies classified, verified facts; the oracle never discovers them.
Use `python scripts/route_policy.py < case.json` for a JSON result.
"""
from __future__ import annotations

import json
import math
import sys
from typing import Any

_BOOL_DEFAULTS = {
    "plan_only": False,
    "root_fit": True,
    "delegation_authorized": False,
    "delegation_available": False,
    "delegate_fit": False,
    "overlapping_writes": False,
    "mandatory_review": False,
    "consequential_security_change": False,
    "existing_review_satisfied": False,
    "reviewer_available": False,
    "optional_review_benefit": False,
    "limits_enabled": False,
    "quota_verified": False,
    "hard_limit": False,
    "required_approval_missing": False,
}
_ENUM_DEFAULTS = {
    "profile": ("AUTO", {"AUTO", "DIRECT", "QUALITY", "ECONOMY"}),
    "risk": ("low", {"low", "medium", "high", "critical"}),
    "benefit": ("none", {"none", "specialist", "deep", "parallel"}),
    "exact_model_status": ("not_required", {"not_required", "verified", "unavailable"}),
}
_ALLOWED = set(_BOOL_DEFAULTS) | set(_ENUM_DEFAULTS) | {"independent_units", "used_percent"}


def route_policy(raw: dict[str, Any]) -> dict[str, Any]:
    """Return an advisory route and gate status, not proof of execution.

    Fitness flags mean quality-floor suitability was already verified by the caller.
    `reviewer_available` means a qualifying distinct reviewer can actually be launched.
    `existing_review_satisfied` means its evidence has been independently reconciled
    against the *current* candidate, not merely that a reviewer was planned.
    Quota data must be current, applicable and verified by the caller.
    """
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    unknown = set(raw) - _ALLOWED
    if unknown:
        raise ValueError(f"unknown fields: {', '.join(sorted(unknown))}")
    data: dict[str, Any] = {}
    for key, default in _BOOL_DEFAULTS.items():
        value = raw.get(key, default)
        if type(value) is not bool:
            raise ValueError(f"{key} must be a boolean")
        data[key] = value
    for key, (default, allowed) in _ENUM_DEFAULTS.items():
        value = raw.get(key, default)
        if not isinstance(value, str) or value not in allowed:
            raise ValueError(f"{key} must be one of {', '.join(sorted(allowed))}")
        data[key] = value
    units = raw.get("independent_units", 1)
    if type(units) is not int or units < 1:
        raise ValueError("independent_units must be a positive integer")
    # OFF means quota data is irrelevant; do not even interpret a supplied value.
    quota = "OFF"
    if data["limits_enabled"]:
        quota = "UNKNOWN"
        percent = raw.get("used_percent")
        if data["quota_verified"] and percent is not None:
            if type(percent) not in (int, float) or not (0 <= percent <= 100) or not math.isfinite(percent):
                raise ValueError("verified used_percent must be a finite number in [0, 100]")
            quota = ("EXHAUSTED" if percent == 100 else "CRITICAL" if percent >= 85
                     else "CONSERVE" if percent >= 60 else "NORMAL")
    profile = data["profile"]
    high = data["risk"] in ("high", "critical")
    required_review = data["mandatory_review"] or data["consequential_security_change"]
    # A critical security change must not receive a low/medium model floor merely
    # because the upstream classifier gave it an inconsistent generic risk label.
    floor = "DEEP" if high or data["consequential_security_change"] else (
        "STANDARD" if data["risk"] == "medium" else "FAST")
    constrained = quota in ("CONSERVE", "CRITICAL", "EXHAUSTED") or profile == "ECONOMY"
    can_delegate = data["delegation_authorized"] and data["delegation_available"]
    may_spawn = can_delegate and profile != "DIRECT"
    can_work = may_spawn and data["delegate_fit"]
    blockers: list[str] = []
    route = "DIRECT"
    reason = "root suitable; avoid unnecessary coordination"
    if data["required_approval_missing"]:
        route, reason = "BLOCKED", "required approval missing"
        blockers.append("required approval missing")
    elif data["exact_model_status"] == "unavailable":
        route, reason = "BLOCKED", "required exact model unavailable"
        blockers.append(reason)
    elif data["hard_limit"]:
        route, reason = "BLOCKED", "actual required execution hard limit"
        blockers.append(reason)
    elif profile == "DIRECT":
        if not data["root_fit"]:
            route, reason = "BLOCKED", "root unsuitable under DIRECT"
            blockers.append(reason)
    elif can_work and (not data["root_fit"] or data["benefit"] != "none"):
        if (data["benefit"] == "parallel" and units >= 2 and not data["overlapping_writes"]
                and not constrained):
            route, reason = "PARALLEL", "independent non-overlapping work with material benefit"
        elif data["benefit"] == "deep" or floor == "DEEP":
            route, reason = "DEEP", "qualified deep specialist adds value"
        elif data["benefit"] == "parallel" and data["root_fit"]:
            route, reason = "DIRECT", "avoid overlapping or constrained parallel work; single writer"
        else:
            route, reason = "DELEGATE", "qualified bounded specialist"
    elif not data["root_fit"]:
        route, reason = "BLOCKED", "no authorized suitable execution path"
        blockers.append(reason)
    elif data["benefit"] != "none":
        reason = "optional delegation unavailable or unsuitable; safe direct fallback"

    # Independent review is a completion gate. It may be blocked even while
    # main work can safely proceed. Never claim that it has run.
    if required_review and data["existing_review_satisfied"]:
        review = "SATISFIED_BY_EXISTING_EVIDENCE"
    elif required_review:
        if not may_spawn or not data["reviewer_available"] or route == "BLOCKED":
            review = "REQUIRED_BLOCKED"
            blockers.append("required independent review not available or not authorized")
        else:
            review = "REQUIRED_PENDING"
    elif data["existing_review_satisfied"]:
        review = "SATISFIED_BY_EXISTING_EVIDENCE"
    elif (data["optional_review_benefit"] and may_spawn and data["reviewer_available"]
          and route != "BLOCKED" and not constrained):
        review = "OPTIONAL_PENDING"
    else:
        review = "NOT_REQUIRED"

    return {
        "route": route,
        "reason": reason,
        "quality_floor": floor,
        "review": review,
        "limit_status": quota,
        "max_parallel_children": 0 if data["plan_only"] or route == "BLOCKED" or not may_spawn else (
            1 if constrained else 2),
        "execution_allowed": not data["plan_only"] and route != "BLOCKED",
        "blockers": blockers,
        "completion_gate": "BLOCKED" if blockers else "PENDING_EXECUTION_AND_VALIDATION",
        "note": "Advisory only: no agents spawned, checks executed, or completion verified.",
    }


def main() -> int:
    try:
        raw = json.load(sys.stdin)
        result = route_policy(raw)
    except (ValueError, TypeError, RecursionError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
