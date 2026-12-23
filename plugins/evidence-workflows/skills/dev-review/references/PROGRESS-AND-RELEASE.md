# Progress, completeness, and release planning

Read during preflight, scoring, implementation planning, and re-verification. The goal is a shorter, evidence-led route to a usable release. Do not equate finding count, test count, a roadmap checkbox, or a high score with completeness.

## 1. Establish which product is being reviewed

Record the target branch/commit, dirty candidate manifest, intended release/version/platforms, latest shipped artifact if relevant, and prior accepted fix commits/trees. Check where each prior fix exists: `Candidate only`, `Integrated`, `Released`, `Absent`, or `Unknown`. Use read-only ancestry/diff/source checks and actual artifact provenance; a branch name or old ledger is insufficient.

When a fresh audit of main lacks an earlier feature-branch fix, label it `Not integrated` and link the prior finding. Do not call it a regression or implement a duplicate without inspecting the existing patch and compatibility. Do not merge it without authority. Distinguish `Still failing`, `Fixed but acceptance missing`, `Fixed but not integrated`, `Regressed after integration`, and `New finding`. Keep original run-bound IDs as cross-references; never renumber history or copy old approval receipts onto new evidence.

For a scoped follow-up, review the changed paths, their shared callers, prior unresolved findings, and relevant release gates first. Expand only for concrete changed dependencies, contracts, runtime, platforms, stale evidence, or a discovered cross-cutting failure. A requested full audit still receives the full declared coverage.

## 2. Requirements and phase acceptance matrix

Before sampling code, inventory applicable approved requirements from product contracts, ADRs, current plans/phase documents, release notes, and user decisions. Record source locations/revisions and resolve conflicts using explicit decisions and supersession evidence. Unaccepted proposals and future backlog are not release requirements. If the authoritative plan is unavailable, report completeness as unknown and continue independent verification.

Maintain one row per independently testable feature/phase acceptance criterion. Each row contains:

- stable requirement ID, feature/phase, authoritative source, expected user outcome, release applicability and reason;
- implementation entry point through persistence/output, relevant integration and dependency wiring, and associated finding IDs;
- acceptance scenario, fixture, platform, failure/recovery branch, evidence reference and candidate revision/tree;
- implementation: `Complete`, `Partial`, `Missing`, `Unknown`, or `Deferred by explicit decision`;
- verification: `Pass`, `Fail`, `Not tested`, `Blocked`, or justified `N/A`;
- delivery: `Candidate only`, `Integrated`, `Released`, `Absent`, or `Unknown`;
- next action/owner for every gap, including the exact decision or access needed.

Trace a feature end to end: exposed entry point -> state/domain behavior -> persistence or output -> save/reopen/restart -> delivery surface. Check flags/defaults, disabled controls, placeholders, platform variants, migration compatibility, and cross-phase handoffs. A module existing or a unit test passing does not prove the feature is wired into the product.

Account for every in-scope criterion. Execute each release-critical acceptance path on its required surface; use risk-based sampling for lower-risk combinations and enumerate omissions. A phase is verified only when all applicable mandatory criteria and dependencies pass on the candidate. Never infer correct completion from checked boxes, commit messages, test totals, or fixing all selected findings. Report counts by both implementation and verification status, with explicit denominators. Claim “all planned features verified” only for the enumerated, approved scope with no applicable missing/partial/unknown/failed/untested/blocked criteria. Preserve deferred scope visibly.

Store these rows in the private ledger's `requirements` extension. It is a human-reviewed evidence matrix, not a machine-certified truth source.

## 3. Scores that explain progress

Display three independent measures:

1. **Observed quality** — uncapped weighted score over evidenced portions, with scope and confidence next to it.
2. **Verified closure** — original findings resolved/total, partial/research counts, and requirements verified/applicable. Keep newly discovered findings separate.
3. **Release readiness** — required gates passed/total and named remaining blockers, independently of the score.

Keep the old capped score only as a secondary **legacy safety score** for historical compatibility. Name each cap-causing finding beside it. For example, observed quality can rise from 8.0 to 8.3 while the legacy score stays 6.4 and release remains Hold. Do not increase ratings merely because work occurred. Explain unchanged ratings, remaining caps, or regressions from evidence. Unknown native acceptance lowers confidence or holds the release; it is not proof that a repaired source defect still occurs.

Use the existing ten lenses, weights, and anchors in HTML-REPORT.md. Freeze an initial scorecard before fixes. Each observed lens needs its tested scope, numeric rating, rationale and evidence references. `Not tested` has no score: exclude its weight from the observed-quality denominator while retaining it in applicable coverage. `N/A` removes it from both denominators with a reason. The measured lens-weight percentage is bookkeeping, not test coverage or a probability of correctness; partial-lens omissions must remain visible.

Store an optional versioned `progress` extension in schema-3 ledgers:

```json
{
  "version": 1,
  "baseline": null,
  "current": {
    "rubricVersion": 1,
    "scopeKey": "approved-release-scope-v1",
    "conditionsKey": "fixture-platform-runtime-v1",
    "evidenceRevision": "current HEAD commit or non-Git candidate label",
    "treeSha256": "SHA-256 of the exact candidate manifest",
    "lenses": [
      {
        "id": "journeys",
        "status": "Observed",
        "score": 8,
        "testedScope": "named journeys and omissions",
        "rationale": "observed behavior supporting the rating",
        "evidenceRefs": ["E-001"],
        "changeReason": "required when this rating differs from the baseline"
      }
    ]
  }
}
```

The example shows one row; supply all ten IDs: `journeys`, `architecture`, `correctness`, `tests`, `security`, `reliability`, `accessibility`, `performance`, `operability`, `delivery`. Non-observed rows use `score: null`, a reason, and a scope description. `baseline` is either a complete immutable snapshot of the first scorecard or null for imported legacy evidence without trustworthy comparable ratings. For a new audit, set baseline equal to the initial current snapshot before the first save with `progress`. Do not fabricate old uncapped scores from capped totals.

Run `<python3> <skill-root>/scripts/review_progress.py <private-ledger-input.json>` before saving. The calculator reads either the ledger or the output of `show`. Set the ledger `score` to the returned `legacySafetyScore` rounded to one decimal. Keep it null when unscored.

On resume and before reuse, approval or delivery, recompute `treeSha256` from the actual candidate using the same manifest convention as the original review. Include staged and unstaged edits and relevant untracked inputs. HEAD alone can stay unchanged across all three.

For Git runs with a saved scorecard or report approval, `show` returns `worktreeChanged`. A true value flags a change in revision, Git status or file metadata. A null value means no comparison is available. This inexpensive check can flag timestamp changes and miss ignored or external inputs. Always verify the actual manifest and fixture. When flagged, recheck affected evidence, refresh the current scorecard references, and clear or replace superseded approval before saving. Preserve the frozen baseline. Never relabel an old receipt with a new digest.

If no lens has observable evidence, both scores are null: display `Not scored`, retain Low confidence and Hold/Blocked, and list the missing evidence. Never fabricate a zero or a numeric baseline merely to finish a report.

Compare aggregate scores only when rubric, weights, declared scope, tested lens portions, applicability and fixture/runtime conditions match. A changed scope/denominator produces “not comparable”; show per-finding progress and start a linked baseline instead of claiming a percentage improvement. Reassess only changed or invalidated lenses, retain valid unchanged evidence with a reuse rationale, and show two decimal places when one-decimal rounding hides a real change. Do not mechanically reward each fix or penalize discovering previously untested scope.

## 4. Plan the release path before implementing

Build a dependency-ordered `releasePlan` in the private ledger and report. For each gate record ID, stage, mandatory/applicable decision and source, pass criterion, exact command/manual action, platform/fixture, owner, estimated effort, dependencies, current status, evidence revision/tree/artifact, next action, and authority needed. Status is `Pass`, `Fail`, `Not run`, `Blocked`, or justified `N/A`. Required gates cannot be downgraded because they are inconvenient. This plan is reviewed by humans/agents; it is not mechanically enforced by the progress calculator.

Separate stages to avoid circular gates:

| Stage | Typical gates | Meaning of passing |
| --- | --- | --- |
| Candidate / integration | Selected acceptance, neighboring regressions, required local checks, graph freshness, scoped peer/council review, required exact-head hosted checks once an authorized push exists | Candidate may be integrated when authorized |
| Release qualification | Approved feature/phase criteria, native/target-browser journeys, clean install, upgrade from supported prior version with retained data, migration/recovery/rollback, final package/provenance, signing/notarization and distribution checks where required | Specific artifact/platform is qualified for authorized publication |
| After publication | Download/install of the published artifact, update channel reachability, deployed smoke and support/rollback signals | The shipped result is observed working within the recorded scope |

Determine the real gates from the product contract and release workflow, not this generic list. Discover long-lead prerequisites early: available devices, fixtures, native input/accessibility controls, hosted permissions, signing environment, dependency advisories, and automatic deployment side effects of push/merge. Run independent safe preflights in parallel; a failing early job must not hide another ecosystem's check. Missing publication authority is a pending action, not a code-quality defect. Do not require post-publication evidence before the first authorized publication; carry an explicit post-publication checklist.

An explicitly authorized candidate push for hosted evidence may precede final approval only if repository and other applicable workflow gates permit it and local acceptance and worker, senior and peer review have passed. Check the remote, ref and automatic deployment effects first. Push authority alone does not cover publication. Use the returned results for the exact candidate before merge or release.

For each blocker distinguish `Implementation defect`, `Acceptance evidence`, `Integration pending`, `Environment/tooling`, `Product decision`, or `Authority`. Give the smallest next action and what passing it unlocks. Continue unrelated authorized work when one gate is blocked. Ask only for the missing decision/access that actually blocks the next action; recognize previously granted authority. Do not repeatedly rebuild unchanged code while waiting for a device or permission.

Show separate integration and release verdicts. Keep ledger `productionVerdict` as the conservative overall production verdict: source-only success with missing required native/release gates remains Hold, even when the bounded change is locally verified. Use “locally verified; hosted checks pending” before an authorized push rather than claiming Merge-ready. `Merge-ready` requires all integration-stage gates on the accepted candidate; release-stage and post-publication gaps stay explicit. No score or council approval authorizes publication.

## 5. Bounded execution and faster follow-up

The audit always produces the matrix and release plan. It does not silently implement them. Existing user selection authorizes the bounded eligible fixes and their necessary tests/docs; a broad request to improve this skill authorizes skill maintenance, not future application fixes or releases. Interpret ordinary selection such as “all fixes in that report” against the single report just shown; record exact run-bound IDs internally. Ask only when the referent or scope is ambiguous. After selection, execute the dependency-ordered slices and continue through every authorized gate that is currently possible.

Keep one canonical evidence packet and one final report per checkpoint. Batch coupled fixes into a coherent slice with separate acceptance results; serialize shared files. Use focused checks during iteration, then the required integration suite on the final candidate. Reuse successful evidence only when file/dependency/configuration/runtime/fixture inputs and affected behavior are unchanged; record why. Any material candidate/report change still invalidates its approval. Preserve the mandatory specialist and council gates; speed comes from targeted work and reuse, never invented receipts or skipped required checks.

Classify full-suite failures against a same-condition baseline as new, unchanged pre-existing, environment-proven, or unexplained. A known baseline failure does not become PASS. Record any explicitly accepted exception separately and preserve product-required gates. Preserve original finding acceptance: if source behavior passes but native acceptance does not, mark partial and identify the missing check; do not weaken acceptance to close the finding.

Re-verification replays acceptance without editing code, keeps original selections/receipts, and reopens a regression when observed. Re-check source provenance before patching. When a check passed on an earlier candidate, do not relabel its old receipt as current. Add current evidence or justified reuse at the final integration boundary. Archive superseded checks in the private `checkHistory` extension before replacing the active `checks` set; preserve failures and reuse rationale there. Every active required check and selected final acceptance must bind the final candidate before Ready. Reuse requires a new explicit review of unchanged relevant inputs; never copy a digest onto an old receipt. The progress validator enforces current-candidate check/acceptance binding for Ready and council revision/tree binding when approval exists; legacy runs remain readable.

Close with: what improved, quality delta/comparability, requirement coverage, integration state, release state, and the next smallest blocking action. Never promise a smooth release on all user machines from sampled verification.
