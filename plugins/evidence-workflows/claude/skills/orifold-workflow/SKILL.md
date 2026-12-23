---
name: orifold-workflow
description: Protect Orifold document fidelity, local privacy, installed macOS behavior and release channels when working on the app or its docs.
license: MIT
---

# Orifold Workflow

Resolve the requested checkout or current Git root and inspect status, worktrees and scoped instructions. Preserve existing edits. Use current Orifold terminology. Keep pdFold and PDFold references only for verified migration paths.

- **Documents.** Keep PDF operations local. Require explicit, user-initiated consent and a preview of outgoing content for cloud or BYOK features. Use disposable PDF fixtures. Test both a changed document and an unmodified control through save, export and reopen. Check geometry, text, rendering and recovery on the real app.
- **Source.** Run focused tests first. For app changes run `swift build`, `swift test` and `git diff --check` against the same candidate. Keep documentation-only checks scoped to affected surfaces.
- **Installed app.** Follow [Local Testing](../localtesting/SKILL.md). Inspect `scripts/install-mac.sh` before use. It may quit an app and remove other copies even with `--no-open`. Prefer package-only checks or an isolated test machine when replacement or cleanup is outside scope. Verify the actual executable, `com.ud.Orifold`, signature, resources, PDFium and the requested flow. Separate ad-hoc launch from distribution acceptance.
- **Docs.** Maintain the established folded-paper design, typography, palette and artwork in place unless a redesign is requested. Check download resolution when release metadata is unavailable. Omit unverified versions and file sizes.
- **Releases.** Use [Release Testing](../releasetesting/SKILL.md) for readiness. Verify hosted jobs, versioned DMG, stable aliases, ZIP, checksums, manifest, installer, live docs and tag alignment. Keep rolling prereleases distinct from stable versions. Release approval is separate.

Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
