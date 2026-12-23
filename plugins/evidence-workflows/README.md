# Evidence Workflows

One portable plugin bundles all 15 original Agent Toolkit skills for Codex and Claude Code.

## General workflows

- `council-review` runs two rounds of independent review per decision, shared across workflows reviewing the same result.
- `dev-review` tracks evidence, comparable progress and release readiness across reviews. Only selected findings proceed to implementation.
- `improve-userflow-design` audits real journeys and replays selected gaps under matching conditions.
- `localtesting` verifies the actual local artifact. Each duplicate removal attempt needs an approved, single-use preview.
- `loop-refine-release` coordinates an explicitly requested implementation through local merge.
- `main-cleanup` audits refs without mutation or reconciles branches and worktrees on explicit request.
- `refresh-docs` updates the README, site, visuals and downloads while preserving the design unless a redesign is requested.
- `tech-debt` traces stack or architecture debt to an observable user impact.

## Public product guardrails

- `folioorb-financial-integrity`
- `golavo-product-trust`
- `orifold-workflow`
- `releasegit`
- `releasetesting`
- `shipped-product-verification`
- `voyalier-product-contract`

The guardrails activate only for their named public products or release workflows. They preserve product contracts, financial-data safety, packaging rules, and shipped-surface verification.

Audit skills default to read-only work. Implementation, merging, publishing, and deployment retain their own explicit authority gates. The public bundle contains no credentials, private workspace data, or developer-home paths.

The plugin works by itself. The default Agent Toolkit profile also installs optional upstream helpers that enrich some workflows; `loop-refine-release` uses its bundled architecture and documentation fallbacks when those helpers are absent.
