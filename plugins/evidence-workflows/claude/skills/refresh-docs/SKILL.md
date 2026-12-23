---
name: refresh-docs
description: Bring a product README, website, downloads and visuals up to date with the verified app. Preserve the existing design unless the user requests a redesign.
license: MIT
---

# Refresh Docs

## Choose the scope before editing

- **Routine refresh.** Correct stale claims, links, instructions, media, accessibility and responsive defects in place. Preserve typography, palette, motifs, layout, hierarchy, routes, navigation, logos and intentional interactions. A request for current docs or a new release does not authorize a redesign.
- **Explicit redesign.** Establish the audience, visual identity and protected elements first. Recompose only the requested surfaces. Preserve the logo concept unless its replacement was requested. Framework replacement, deleting routes or assets, and external publication need separate authority.
- **Audit only.** Return discrepancies and evidence without edits.

Honor a named surface. Otherwise reconcile the existing README and public site together. Do not invent a site or distribution channel. If another documentation workflow is running, share one fact sheet and one diff. Let it handle technical docs and release notes while this skill owns public presentation. Never have both rewrite the same page in succession.

## Establish facts once

1. Read applicable project and design instructions, including those nested under the site. Inspect status, revision and worktrees. Preserve user changes, including overlapping content. Isolate edits or ask when intent cannot be separated safely.
2. Query any existing Graphify graph before broad cross-file searches. Trace source pages, generated output, assets, builds, installers, release workflows and public URLs. Edit authoritative sources and regenerate only tracked outputs.
3. Compare the requested version with the deployed site, latest published release and candidate. Keep one row per changed claim or visual with evidence, version, status and destinations. Cover the product's job, actual UI terms, support, privacy, storage, network use, prerequisites, limitations and release channels as relevant. Never advertise an unpublished build as available.
4. Inspect the runnable app with a proven isolated profile or demo fixture for behavioral and screenshot claims. If unavailable, use verified static evidence and flag runtime gaps. Never fabricate UI, metrics, platform support, signing, quotes or links.
5. Name the bounded changes in a short plan, then proceed. If already accurate, report what was verified and leave the files alone.

## Apply only the relevant checks

Use the [Public Surface Standard](references/public-surface-standard.md) by section. Consult the full standard for a complete redesign. Its examples describe possible choices within the requested scope.

- **README and site (§§1–6).** Explain the user's first task, trust boundary and next action early. Keep deeper developer content accessible. Use real examples and accessible text labels. When redesign is authorized, derive type, color, hierarchy, motion and layout from the product. Avoid generic templates and preserve existing strengths.
- **Visuals (§§7–8).** Retain accurate assets and editable originals. Recapture changed states using safe fixtures. Inspect for private paths, personal data, secrets and notifications before sharing. Check SVG structure, dimensions, contrast, clipping, alt text and rendered output. Trace changed filenames through icons, metadata, social previews, posters, preloads and generated copies.
- **Downloads (§9).** Match each supported platform, architecture, version, file, prerequisite, checksum and signing caveat to published evidence. Test the visible action, redirects and static fallback with dynamic resolution unavailable. Link to a clearly labeled release page if no stable direct asset exists.
- **Rendered changes (§10).** Capture the existing design before visual edits. Compare the same pages, themes and viewport sizes afterward. Verify the documented mobile and desktop matrix, overflow, keyboard, zoom, focus, reduced motion, failed requests and console errors in the target browser. Inspect GitHub rendering for README changes. Flag unavailable checks.

## Verify and deliver

Run the relevant repository checks and production build for the changed surfaces. Test links, anchors, route generation, badges, commands and asset paths. Search for stale versions, obsolete claims, missing consumers and accidental private files (§11). Refresh an existing graph with `graphify update .` and a scoped query after changes. Inspect `git diff --check`, the final diff and status.

Follow [Council Review](../council-review/SKILL.md) on the verified result before material delivery, commit or push. A waiver to report partial work does not waive the two-round, four-reviewer push gate. Require separate explicit authority for commits, pushes, PRs, merges, deployments, tags and releases. When authorized, verify remote results after delivery.

Lead with the useful change. Link the affected files, summarize checked pages, assets, downloads and material corrections, and identify gaps. Report local, hosted, published and live status separately.
