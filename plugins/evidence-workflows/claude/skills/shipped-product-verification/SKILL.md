---
name: shipped-product-verification
description: Verify the installed, downloaded or live surface of Orifold, Golavo, Voyalier or FolioOrb against a specific release or candidate.
license: MIT
---

# Shipped Product Verification

Identify the requested surface first. “Latest” might mean the installed copy, published stable channel, candidate commit or deployed URL. Resolve it from the request and authoritative metadata. Inspect the existing surface before any replacement. Preserve local edits, installations, data, models and worktrees.

## Match each claim to evidence

Use only the rows that apply. Record the identity, environment, observed outcome and any blocker for each. Reuse matching evidence from the same run. Never promote a local build into proof of a downloaded or published artifact.

| Claim | Required evidence |
| --- | --- |
| Source or candidate | Checkout, branch, commit and dirty state. Run the repository's required build and test gates for candidate work. |
| Hosted checks | Exact commit, workflow attempt, required jobs and any skipped or failed steps. |
| Distributed bytes | Release channel, tag target, version, expected platform assets, size, checksum, signatures and updater manifest. Inspect bundle metadata, resources and sidecars. |
| Installed behavior | Exact executable, OS and architecture, isolated fixture and observed user outcome. Separate clean install, upgrade with retained fixture data and relaunch. |
| Public site | Actual live URL, redirect destination and version served. Confirm downloads resolve to the intended bytes. |

For local build or cleanup work follow [Local Testing](../localtesting/SKILL.md) once. Check profile isolation across helpers and restarts before touching writable app state. Use an isolated account when overrides cannot be proven. Never use real records or credentials as fixtures. Cleanup requires a verified replacement, exact preview and separate approval.

## Pick the relevant product checks

- **Orifold** — `com.ud.Orifold`, open/import, editing fidelity, PDF engines, save/export/reopen and duplicate installations.
- **Golavo** — sidecar startup, deterministic forecasts, evidence-bound narration and signed updater targets.
- **Voyalier** — local trip workflows, redaction, city packs, versioned contracts, updater and release approvals.
- **FolioOrb** — portfolio integrity, migration and recovery, honest metrics and update behavior.

Recheck source state if a checkout was used. Report `PASS` for all required evidence, `PASS WITH FOLLOW-UPS` for nonblocking gaps, `HOLD` for confirmed blockers or `BLOCKED` when required proof is unavailable. Identify missing platforms and distinguish automated from manual checks. Verification grants no release or deployment authority.

Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
