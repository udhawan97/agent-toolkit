---
name: releasetesting
description: Assess Orifold release readiness on the actual macOS app, covering editing fidelity, batch import, document recovery and packaging. Audit by default.
license: MIT
---

# Release Testing

State the mode first. **Audit** is read-only. Preserve the checkout, installed app, original documents, packages and public surfaces. Use isolated fixtures and scratch build outputs. **Audit and fix** requires explicit authority to repair confirmed blockers locally. Neither mode implies permission to install, prune, commit, push, tag, publish or deploy.

## Identify the evidence

Resolve the target commit, worktrees, installed or packaged artifact, version, architecture and runtime. Inspect project instructions and record the starting status. If source and app differ, keep the results separate. Inspect the installer before use. `scripts/install-mac.sh --clean --verbose` can replace the current app, quit a process and remove duplicates. For an audit inspect an existing install or a disposable fixture. Never run the installer against a user's live profile for convenience.

Run `swift build`, focused tests for affected areas, `swift test` and `git diff --check` for the release candidate. Verify the installed path, process, bundle metadata, resources, PDFium and `codesign --verify --deep --strict`. Local ad-hoc acceptance and Gatekeeper distribution approval are separate checks.

## Cover each applicable journey

Use one matrix per candidate. Record pass, fail, blocked, untested or justified non-applicability, the fixture and evidence for each outcome. For broad testing with delegation available and authorized, split the five areas below across up to five independent reviewers with disjoint write scopes.

| Area | Required checks |
| --- | --- |
| Editing fidelity | Compare no-op and edited export against the original. Test duplicate text, long and multiline content, missing or substituted fonts, layout, spacing, margins, rotations, cropping and OCR. Verify undo, redo, save, export, reopen and supported source round trips. |
| Import and stress | Open PDFs and mixed supported files. Import 50 files. Record the largest reliable count actually tested. Exercise picker, sidebar, drag/drop, large, empty, corrupt and unsupported files, progress, ordering, cancellation and error recovery. |
| Document features | Search, OCR and repair, forms, annotations including highlight, draw and erase, comments, page deletion, reordering, navigation, print/export bytes and supported protected documents. |
| Workspace | Launch, selection changes, sidebar, recovery, keyboard navigation, Save, Save As, reopen and relaunch persistence. Check source documents remain intact. |
| Delivery | Verify SwiftPM and Xcode resource parity, package contents, installer behavior, release docs, required tests and observable performance regressions. Flag incidental hygiene separately. |

Manually exercise the core journeys on the target app. Use real disposable documents and compare both rendered pages and saved output. A passing build cannot establish UI fidelity. If a required surface is unavailable, identify that missing evidence.

## Bound the repair loop

1. Audit once. Treat crashes, hangs, data loss, broken core flows, unintended edits, unreadable or materially wrong output, failed 50-file import, serious feature regressions and failed required build, test or distribution gates as blockers.
2. Only in **Audit and fix**, repair confirmed blockers at the smallest safe source and add focused regression cases. Preserve unrelated changes. Leave cosmetic polish, unsupported edge cases and speculative work as follow-ups.
3. Replay the original failure and neighboring cases. Allow at most two regression loops. If the candidate changes, rerun affected checks and confirm required final gates. Stop with unresolved risks visible.

## Verdict

- `HOLD` for confirmed unresolved blockers.
- `BLOCKED` when required proof is unavailable.
- `PASS WITH FOLLOW-UPS` when required checks pass and only nonblocking work remains.
- `PASS` when all applicable required automated and manual checks pass with no outstanding issues.

Follow [Council Review](../council-review/SKILL.md) before material delivery. Lead with one verdict and the exact target. Include changed files and fixes, tests and manual coverage, 50-file and maximum tested count, editing fidelity, blockers and follow-ups.
