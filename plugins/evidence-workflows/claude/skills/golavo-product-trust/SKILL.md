---
name: golavo-product-trust
description: Protect Golavo forecast integrity, AI explanations, data packs, model lifecycle and packaged desktop releases when those surfaces change.
license: MIT
---

# Golavo Product Trust

Identify the checkout, revision, local changes and affected surface. Preserve user worktrees, `data/artifacts/`, bundled packs and local models. Do not pull a model as a prerequisite for unrelated tests. If downloads are declined, stop any pull you started, check for partial files and preserve existing user data.

## Test the changed boundary

- **Forecasts and data.** Statistical and deterministic models own every number and verdict. Use a fixed fixture to trace the inputs through the sealed forecast. Check provenance, hashes, freshness, license separation and failure on invalid data. Include artifact validation for model or pack changes.
- **AI and UI.** Compare the same sealed forecast with narration available, unavailable and rejected. Citations and numbers must come from the evidence bundle. Reject unsupported claims and keep the deterministic verdict visible and unchanged. Check cancellation and error recovery.
- **Desktop.** Use an isolated profile and the actual installed package. Check cold start, sidecar readiness, missing-model behavior and cancellation. Exercise Fast and Deep analysis on a real fixture with a provisioned model when in scope. Record unavailable model or platform checks separately.

Start with focused tests. Confirm broader commands against the checkout and CI before running the applicable set.

```sh
make test
make validate
make lint
(cd ui && npm test -- --run && npm run typecheck && npm run build && npm run test:e2e)
cargo check --manifest-path desktop/src-tauri/Cargo.toml --locked
git diff --check
```

## Release evidence

For release work, match the validated revision to the remote branch, tag, hosted jobs, inventory and published bytes. Check each required installer, signature, checksum, `latest.json` target and live download link. Report clean install and upgrade results per platform. Keep release readiness on hold for missing required native or signing evidence. Verification alone grants no publication authority.

Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
