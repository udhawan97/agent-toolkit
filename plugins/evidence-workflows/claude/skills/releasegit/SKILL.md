---
name: releasegit
description: Prepare or ship an explicitly requested Orifold GitHub release and verify its commit, hosted build, installers, checksums and live downloads.
license: MIT
disable-model-invocation: true
---

# ReleaseGit

Resolve the active Orifold checkout, target remote, release channel, version and exact commit. Preparation or readiness alone grants no publication authority. Use [Release Testing](../releasetesting/SKILL.md) for a read-only audit. Preserve unrelated changes and never include them in release bytes.

## Establish the candidate

- Check status, HEAD, remote default and the requested remote tag, peeling annotated tags to commits. Inspect the current release workflow, install scripts and previous release. Distinguish a rolling `Orifold-latest` prerelease from a versioned stable release.
- If an immutable version tag exists at a different commit, return `HOLD`. Never move, delete or recreate it. For a matching tag, inspect existing jobs, drafts and public assets before any retry. Verify an already published release instead of publishing it twice.
- Inspect push, tag and dispatch triggers. Even a main-branch push may publish rolling assets. Confirm authority for every external effect. Recheck the commit and tag immediately before an authorized action.

## Verify before publication

Run repository-required gates on the exact candidate. Reuse matching evidence from the same run. Before release builds, tags or publication run `graphify update .` and verify a scoped query if a graph exists. A failed refresh blocks release. For the universal package path, check script flags first and use a disposable checkout and fresh private output directory.

```zsh
(
  set -eu
  package_dir="$(mktemp -d)"
  swift build
  swift test
  git diff --check
  zsh -n install.sh
  zsh -n scripts/install-mac.sh
  zsh -n scripts/uninstall-mac.sh
  ORIFOLD_UNIVERSAL=1 ./scripts/install-mac.sh --clean --no-open --package-only --package "$package_dir/Orifold.zip"
)
```

Verify installed acceptance separately. Inspect installer side effects, including replacement and duplicate removal, before any local install. Use [Local Testing](../localtesting/SKILL.md). Never replace a user's copy merely to inspect a package. Revalidate authorized fixes on the new candidate.

## Publish and check delivery

Only when explicitly authorized and required gates pass, use the repository's release workflow. Follow the exact commit and job attempt to completion. Investigate failed or skipped required steps. Never bypass signing or review.

Check title, channel, latest status, tag and expected assets. Download the published versioned DMG, stable-name `Orifold.dmg`, `Orifold.zip`, checksums and `manifest.json` into fresh scratch space. Verify checksums, alias equality, app identity, architectures, frameworks, resources and `codesign --verify --deep --strict`. Test the actual distributed image, installer path and live download links. Recheck remote branch and tag alignment.

Report commit, channel, version, checks, verified assets, installed and live outcomes, residual risks and the [release verdict](../releasetesting/SKILL.md). Follow [Council Review](../council-review/SKILL.md) at required delivery checkpoints and before final reporting.
