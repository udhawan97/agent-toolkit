---
name: folioorb-financial-integrity
description: Protect FolioOrb portfolio calculations, imports, SQLite data, migrations and installed updates when reviewing, changing or shipping the app.
license: MIT
---

# FolioOrb Financial Integrity

Check the target revision, changes and CI first. Preserve live databases, credentials and Application Support across tests, upgrades and cleanup. Use synthetic portfolios and offline market fixtures. Exclude real holdings, secrets and private paths from evidence, commits and artifacts.

## Isolate before import

Check the checkout's source and packaged path resolution, environment loading and test fixtures. Redirect the entire profile and SQLite database before importing the app. For checkouts supporting the CI overrides, run from the repository root in the project environment.

```sh
(
  set -eu
  umask 077
  profile="$(mktemp -d)"
  profile="$(cd "$profile" && pwd -P)"
  mkdir "$profile/database"
  export FOLIOORB_DATA_DIR="$profile" DATABASE_URL="sqlite:///$profile/database/portfolio.db"
  export ANTHROPIC_API_KEY=""
  python -m compileall -q app run.py tests
  python -m pytest -q
  git diff --check
)
```

Confirm effective paths in the test process and after any packaged relaunch. If isolation is uncertain, skip that launch and continue safe checks. Never use a shared test filename or a copy of live data by default.

## Verify the affected outcome

- **Metrics.** Trace a small known trade history through holdings, partial sales, cost basis, realized and unrealized totals, DCA and classifications as applicable. Compare with independently calculated expectations. Label incomplete history, stale quotes and unsupported broker fields. Missing values must not silently become zero.
- **Import or UI.** Test supported CSV round trips, duplicate or rejected rows and dashboard totals after reopen. Run relevant Python regressions even for frontend changes. Verify user-visible behavior in the running app.
- **Storage or updater.** Exercise upgrade, backup, recovery from a failed migration and repeat launch against a disposable prior-version fixture. Compare balances and row counts before and after.
- **Release.** Check version/tag and commit alignment, CI and security jobs, macOS and Windows artifacts, `SHA256SUMS.txt`, signing policy, installer and updater behavior, and live links. Distinguish stable from `latest-main`. Report each untested platform explicitly.

Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
