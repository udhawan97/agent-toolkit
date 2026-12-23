#!/usr/bin/env python3
"""Compute evidence-based score progress; never certify readiness or authorize work."""

from __future__ import annotations

import argparse
import copy
import json
import math
import re
from pathlib import Path
from typing import Any

WEIGHTS = {
    "journeys": 15, "architecture": 15, "correctness": 15, "tests": 10,
    "security": 10, "reliability": 10, "accessibility": 10,
    "performance": 5, "operability": 5, "delivery": 5,
}
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")
    return value


def snapshot(value: Any) -> dict[str, Any]:
    """Validate one immutable scoring snapshot and return reproducible arithmetic."""
    if not isinstance(value, dict) or value.get("rubricVersion") != 1:
        raise ValueError("scorecard requires rubricVersion 1")
    for key in ("scopeKey", "conditionsKey", "evidenceRevision"):
        text(value.get(key), key)
    if not SHA256.fullmatch(text(value.get("treeSha256"), "treeSha256")):
        raise ValueError("scorecard requires a candidate tree SHA-256")
    rows = value.get("lenses")
    if not isinstance(rows, list) or len(rows) != len(WEIGHTS):
        raise ValueError("scorecard must account for all ten lenses")
    seen: set[str] = set()
    measured = applicable = numerator = 0.0
    for row in rows:
        if not isinstance(row, dict):
            raise TypeError("lens must be an object")
        key = row.get("id")
        if key not in WEIGHTS or key in seen:
            raise ValueError("unknown or duplicate lens")
        seen.add(key)
        status = row.get("status")
        if status not in {"Observed", "Not tested", "N/A"}:
            raise ValueError("invalid lens status")
        text(row.get("rationale"), f"{key}.rationale")
        text(row.get("testedScope"), f"{key}.testedScope")
        score = row.get("score")
        if status == "Observed":
            if isinstance(score, bool) or not isinstance(score, (int, float)) or not math.isfinite(score) or not 0 <= score <= 10:
                raise ValueError("observed lens score must be finite and between 0 and 10")
            refs = row.get("evidenceRefs")
            if not isinstance(refs, list) or not refs:
                raise ValueError("observed lens needs evidence references")
            for ref in refs:
                text(ref, "evidence reference")
            measured += WEIGHTS[key]
            numerator += score * WEIGHTS[key]
        elif score is not None:
            raise ValueError("unknown or inapplicable lens cannot have a numeric score")
        if status != "N/A":
            applicable += WEIGHTS[key]
    return {
        "qualityScore": round(numerator / measured, 3) if measured else None,
        "observedWeight": measured,
        "applicableWeight": applicable,
        "observedWeightPercent": round(100 * measured / applicable, 1) if applicable else None,
    }


def evaluate(progress: Any, findings: list[dict[str, Any]]) -> dict[str, Any]:
    if not isinstance(progress, dict) or progress.get("version") != 1:
        raise ValueError("progress requires version 1")
    current = progress.get("current")
    result = snapshot(current)
    # Keep legacy ledger score semantics. Quality is displayed separately and never capped.
    unresolved = [f for f in findings if f.get("status") != "Resolved"]
    caps = [(3.9, f) for f in unresolved if f.get("severity") == "P0 Blocker"]
    caps += [(6.4, f) for f in unresolved if f.get("severity") == "P1 Major"]
    cap = min((c for c, _ in caps), default=None)
    raw = result["qualityScore"]
    result["legacySafetyScore"] = min(raw, cap) if cap is not None and raw is not None else raw
    result["cap"] = cap
    result["capFindingIds"] = [f["id"] for c, f in caps if c == cap]
    result["qualityDelta"] = None
    result["comparison"] = "No comparable baseline"
    baseline = progress.get("baseline")
    if baseline is not None:
        before = snapshot(baseline)
        old_rows = {row["id"]: row for row in baseline["lenses"]}
        same = all(baseline[key] == current[key] for key in ("rubricVersion", "scopeKey", "conditionsKey"))
        same = same and all(
            old_rows[row["id"]][key] == row[key]
            for row in current["lenses"] for key in ("status", "testedScope")
        )
        if same and before["qualityScore"] is not None and raw is not None:
            result["qualityDelta"] = round(raw - before["qualityScore"], 3)
            result["comparison"] = "Comparable"
            for row in current["lenses"]:
                if row["status"] == "Observed" and row["score"] != old_rows[row["id"]]["score"]:
                    text(row.get("changeReason"), f"{row['id']}.changeReason")
        elif not same:
            result["comparison"] = "Scope or evidence conditions changed; no aggregate delta"
    return result


def validate_ledger_progress(state: dict[str, Any]) -> None:
    """Optional extension: old ledgers remain readable and are never rewritten here."""
    progress = state.get("progress")
    if progress is None:
        return
    result = evaluate(progress, state["findings"])
    expected = result["legacySafetyScore"]
    if state.get("score") != (round(expected, 1) if expected is not None else None):
        raise ValueError("ledger score must equal the rounded computed legacySafetyScore")
    revision = state["repository"]["currentRevision"]
    if revision is not None and progress["current"]["evidenceRevision"] != revision:
        raise ValueError("current scorecard evidence revision differs from active candidate")
    approval = state.get("reportCouncilApproval")
    if approval and progress["current"]["treeSha256"] != approval["candidateDigest"]:
        raise ValueError("current scorecard tree differs from council candidate")
    if approval and progress["current"]["evidenceRevision"] != approval.get("evidenceRevision"):
        raise ValueError("current scorecard evidence revision differs from council approval")
    if state.get("productionVerdict") in {"Ready", "Ready with follow-ups"}:
        candidate = progress["current"]["treeSha256"]
        for check in state["checks"]:
            if check["required"] and check["treeSha256"] != candidate:
                raise ValueError("ready progress requires required checks on the current candidate")
        for finding in state["findings"]:
            if finding.get("selected") and finding["implementationReceipts"]["seniorFinal"]["treeSha256"] != candidate:
                raise ValueError("ready progress requires selected acceptance on the current candidate")


def validate_progress_transition(old: dict[str, Any], new: dict[str, Any]) -> None:
    """A baseline is immutable within a run; changed scope requires a linked run."""
    prior = old.get("progress")
    if prior is None:
        return
    after = new.get("progress")
    if not isinstance(after, dict) or prior.get("baseline") != after.get("baseline"):
        raise ValueError("do not remove progress or rewrite its baseline within a run")


def ledger_scores(data: dict[str, Any]) -> dict[str, Any]:
    """Read a saved ledger or the response from review_ledger.py show."""
    state = data["state"] if data.get("found") is True else data
    if not state.get("progress"):
        raise ValueError("no progress scorecard in this run")
    return evaluate(state["progress"], state["findings"])


def self_test() -> None:
    current = {
        "rubricVersion": 1, "scopeKey": "release-v1", "conditionsKey": "mac-fixture-a",
        "evidenceRevision": "candidate", "treeSha256": "a" * 64,
        "lenses": [{"id": key, "status": "Observed", "score": 8,
                    "testedScope": key + " primary path", "rationale": "Observed fixture behavior",
                    "evidenceRefs": ["E-" + key]} for key in WEIGHTS],
    }
    finding = {"id": "DR-demo-001", "severity": "P1 Major", "status": "Partially resolved"}
    progress = {"version": 1, "baseline": copy.deepcopy(current), "current": current}
    assert evaluate(progress, [finding])["qualityScore"] == 8
    current["lenses"][2].update(score=10, changeReason="Original failure and neighboring states now pass")
    improved = evaluate(progress, [finding])
    assert improved["qualityDelta"] == .3 and improved["legacySafetyScore"] == 6.4
    assert evaluate(progress, [dict(finding, status="Resolved")])["legacySafetyScore"] == 8.3
    expanded = copy.deepcopy(progress)
    expanded["current"]["conditionsKey"] = "new-platform"
    assert evaluate(expanded, [finding])["qualityDelta"] is None
    unknown = copy.deepcopy(progress)
    unknown["current"]["lenses"][-1].update(status="Not tested", score=None)
    result = evaluate(unknown, [])
    assert result["observedWeightPercent"] == 95 and result["qualityDelta"] is None
    unknown["current"]["lenses"][-1].update(status="N/A")
    assert evaluate(unknown, [])["applicableWeight"] == 95
    partial = copy.deepcopy(progress)
    for card in (partial["baseline"], partial["current"]):
        card["lenses"][-1].update(status="Not tested")
        del card["lenses"][-1]["score"]
    assert evaluate(partial, [])["qualityDelta"] == .316
    unscored = copy.deepcopy(progress)
    for row in unscored["current"]["lenses"]:
        row.update(status="Not tested", score=None)
    assert evaluate(unscored, [])["qualityScore"] is None
    validate_ledger_progress({"progress": unscored, "score": None, "findings": [],
                              "repository": {"currentRevision": "candidate"},
                              "productionVerdict": "Hold", "coverageConfidence": "Low"})
    p0 = dict(finding, severity="P0 Blocker", status="Deferred")
    assert evaluate(progress, [p0])["legacySafetyScore"] == 3.9
    for mutate in (
        lambda p: p["current"].update(treeSha256=10**63),
        lambda p: p["current"]["lenses"][0].update(score=float("nan")),
        lambda p: p["current"]["lenses"][0].update(score=True),
        lambda p: p["current"]["lenses"][0].update(evidenceRefs=[]),
        lambda p: p["current"]["lenses"][0].update(id="correctness"),
        lambda p: p["current"]["lenses"][2].pop("changeReason"),
    ):
        bad = copy.deepcopy(progress)
        mutate(bad)
        try:
            evaluate(bad, [])
        except ValueError:
            pass
        else:
            raise AssertionError("invalid scoring evidence accepted")
    state = {"progress": progress, "score": 6.4, "findings": [finding],
             "repository": {"currentRevision": "candidate"}, "reportCouncilApproval": None}
    assert ledger_scores({"found": True, "state": state}) == ledger_scores(state) == improved
    validate_ledger_progress(state)
    stale_ready = dict(state, productionVerdict="Ready", checks=[{"required": True, "treeSha256": "b" * 64}])
    for bad in (dict(state, score=8.3), dict(state, repository={"currentRevision": "stale"}),
                dict(state, reportCouncilApproval={"candidateDigest": "b" * 64}),
                dict(state, reportCouncilApproval={"candidateDigest": "a" * 64, "evidenceRevision": "stale"}),
                stale_ready):
        try:
            validate_ledger_progress(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("mismatched ledger accepted")
    changed = copy.deepcopy(state)
    changed["progress"]["baseline"]["scopeKey"] = "changed"
    try:
        validate_progress_transition(state, changed)
    except ValueError:
        pass
    else:
        raise AssertionError("baseline rewrite accepted")
    print("Progress self-test passed: capped progress, comparability, unknowns, invalid inputs, candidate binding, immutable baseline")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", nargs="?", type=Path, help="Ledger or show JSON containing progress")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.ledger:
        try:
            result = ledger_scores(json.loads(args.ledger.read_text(encoding="utf-8")))
        except (OSError, KeyError, TypeError, ValueError, AttributeError) as error:
            parser.error(str(error))
        print(json.dumps(result, indent=2, allow_nan=False))
    else:
        parser.error("provide a ledger JSON or --self-test")


if __name__ == "__main__":
    main()
