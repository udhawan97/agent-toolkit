---
name: voyalier-product-contract
description: Apply Voyalier architecture, local trip data, consent, accessibility, city pack and desktop release requirements.
license: MIT
---

# Voyalier Product Contract

Read the checkout's `AGENTS.md` first. Keep a local-first trip workspace. Never infer permission to book travel, send private details or act as an authority.

- Keep deterministic rules and validation in Rust core. Put I/O, persistence and secret access behind application services. Keep Tauri and Axum thin and the UI on the versioned gateway. Breaking changes require an ADR and coordinated consumers.
- Treat documents, pages, providers and model output as untrusted. Preserve provenance, timestamps, hashes, license, confidence and redaction. Remote AI requires explicit consent and a preview of outgoing content.
- Use synthetic trips, offline fetchers and in-memory secrets in tests. Before native use confirm the effective database, sidecars, vault and credential store on first launch **and restart**. `VOYALIER_DATA_DIR` alone does not prove isolation. If a relaunch can fall back to a real profile, use an isolated OS account or withhold that test. Never inspect real trips or credentials as a fallback.
- Exercise the changed journey through save, reopen and recovery. Preserve keyboard, screen-reader, contrast, reduced-motion and 200% zoom behavior. Use focused checks first, then `./scripts/check.sh` and `git diff --check` for the candidate.
- For release work distinguish dry runs, protected signing, drafts and approved publication. Verify target versions, DMG, EXE, MSI, signatures, `latest.json` updater target, platform checksums, compatible city packs, live docs and tag alignment. A test-key updater run provides no production signing proof. Report clean install and retained-data upgrade separately per OS. Require all applicable approvals and evidence before publication.

Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
