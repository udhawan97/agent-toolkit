---
name: localtesting
description: Build, install or smoke-test the active project using its documented local workflow. Verify the exact artifact and preview duplicate macOS apps when appropriate.
license: MIT
---

# Project-Aware Local Testing

## Resolve the request

Use the user's target or the active Git root. For non-Git folders require a clear project manifest. Never carry product names, identifiers, install paths or commands over from another run. If the runner fails before launch, retry a trivial command to distinguish runner failure from build failure.

Read applicable project and product instructions. Inspect the documented local workflow and follow its script into the relevant manifest. Expand the search only if commands, target or output are unclear. Record the revision, dirty state, target, command, expected path and smoke test. Ask only for unresolved material choices.

- **Verify an existing install.** Identify and test that copy first. Rebuilding or replacing it can destroy the evidence.
- **Build or refresh.** Use the canonical build or installer. Default “latest commit” to local HEAD. For latest remote, fetch and compare before selecting the exact commit. When a committed build is requested from a dirty tree, use a detached disposable worktree at that commit. Preserve the original checkout and report any excluded edits. Include local edits only when requested.
- **Clean or wipe.** Limit this to requested generated test artifacts. Protect source, worktrees, models, credentials, documents, databases and application state. Duplicate removal requires its own preview approval below.

## Build once, prove the result

1. Inspect scripts for writes, termination, automatic launch, downloads and relaunch. Protect unsaved work. Use the documented no-open path if isolation is needed before first launch. Verify disposable data, profile and service paths for the app, helpers and restarts. Environment variables alone cannot prove a packaged relaunch stayed isolated. If isolation cannot be established, continue safe checks and identify the untested step.
2. Run the documented workflow from the selected root. Keep the first actionable error and log location. On failure, skip cleanup. Never substitute a previous artifact for a failed build.
3. Confirm output and install paths, identity, build/version, and correspondence to the selected output by digest where meaningful. Reuse this evidence across requested workflows only for the same artifact, environment and fixture.
4. Exercise one bounded real user action, including its observable result. For web, CLI or service work, verify the running URL, executable or endpoint and skip bundle cleanup. For installed apps launch the exact path, confirm the running executable originates there and test the requested flow. Distinguish a running process from a successful task.
5. On macOS derive `CFBundleIdentifier`, executable and canonical destination from the project and installed bundle. Run `codesign --verify --deep --strict --verbose=2 "$CANONICAL_APP"` when applicable. Report local ad-hoc signing separately from notarization. A failed `spctl` assessment alone need not block local testing when signing and launch pass and policy permits.

## macOS duplicates

Only after successful replacement and verification, preview duplicates with the bundled helper. Set `SKILL_DIR` to the loaded skill's directory. Set `BUILD_ROOT` to the proven generated output directory or omit the scan-root option if unnecessary. Use proven project values and a fresh private directory.

```sh
CLEANUP_RECEIPT_DIR="$(mktemp -d)" && chmod 700 "$CLEANUP_RECEIPT_DIR" &&
CLEANUP_RECEIPT="$CLEANUP_RECEIPT_DIR/approved-preview.receipt" &&
"$SKILL_DIR/scripts/cleanup-old-app-copies.sh" \
  --canonical-app "$CANONICAL_APP" --bundle-id "$BUNDLE_ID" \
  --scan-root "$BUILD_ROOT" --receipt "$CLEANUP_RECEIPT"
```

- Never grant the entire checkout as a cleanup root by default. Supply additional build roots, `--legacy-bundle-id` or `--legacy-executable` only with repository evidence. Check both current and proven former identifiers in Spotlight. Distinguish stale index entries from live bundles.
- No candidates means no apply or approval request. Otherwise show the exact proposed paths and require explicit approval for that preview. A build request alone grants no removal authority. Keep the canonical app, identity mismatches, outside-root matches, mounted volumes and Trash untouched.
- Only after approval repeat the same arguments with the same receipt plus `--apply`. The helper compares bundle IDs, executables, signing team where present and receipt fingerprints before moving approved copies to Trash. Each attempt consumes the preview, even on mismatch. Never remove the `.used` marker to retry. After refusal or cancellation start with a fresh directory, preview and approval.
- Verify LaunchServices and live Spotlight matches. Report remaining paths and errors. Never reset the whole index, clear all DerivedData or remove support data to resolve duplicates.

Recheck source status. Report the tested revision, exact artifact and path, build/install and smoke outcomes, cleanup state and remaining gaps. Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
