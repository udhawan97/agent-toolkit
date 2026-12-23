---
name: main-cleanup
description: Audit Git branches and worktrees, rescue unique changes and safely synchronize the default branch. Run cleanup only on explicit request.
license: MIT
disable-model-invocation: true
---

# Main Cleanup

## Scope first

An explicit `/main-cleanup` or equivalent execution request covers inventory, isolated integration, checks, normal default-branch synchronization for a user-owned repo and cleanup of proven integrated branches within scope. Respect narrower instructions, repository protections and review requirements. A plan, status or audit stays read-only. No force pushes, history rewrites, releases, tags or deployments are implied.

State a short plan. If fixes, docs and cleanup are requested together, establish one inventory now, integrate the authorized changes before final verification and keep release work separate. Never include unrelated work to obtain a clean status.

## Inventory once

Read repository instructions and verify the Git root, remotes, ownership and default branch. Prefer the designated remote's advertised HEAD over a branch merely named `main`. Check for in-progress operations. Redact credential-bearing remote URLs.

```sh
git --no-optional-locks status --short --branch
git worktree list --porcelain
git for-each-ref --format='%(refname) %(objectname) %(symref) %(upstream:short) %(committerdate:iso8601) %(subject)' refs/heads refs/remotes
```

- Save the original refs before any pruning. Compare each relevant remote with `git ls-remote --symref <remote> HEAD 'refs/heads/*'`. In audit mode use read-only queries and `git --no-optional-locks status` throughout. Never fetch, prune, switch, create worktrees or mutate refs in that mode. Mark unavailable objects and unreachable remotes unverified.
- In execution mode fetch current branch tips without pruning first. Reconcile the listing with fetched refs, including remote-only and locally stale branches. Check open and recently closed PRs when available.
- Inspect staged, unstaged and untracked changes in **each** worktree. Account for detached HEADs and local-only default-branch commits. Preserve active, dirty, locked or inaccessible worktrees. Never stash, reset, clean or overwrite user changes.

## Classify before building

Use the verified default tip as the base. Group identical commit IDs for content analysis, retaining separate ownership, PR, worktree and protection decisions for every ref. Ignore symbolic aliases as candidates. Use `git for-each-ref --merged=<base>` to identify reachable history in one pass. Check for subsequent reverts and unresolved intent before assuming a feature is present.

For divergent tips inspect dependencies, commit intent, changed files, tests, generated output and linked PRs. Use `git log --left-right --cherry-pick <base>...<tip>`, `git cherry`, merge bases, `git range-diff` and final content as appropriate. For squash merges and partial replays, compare the actual change with the current tree. A merge flag, age, name, patch ID or green CI alone proves too little. Query an existing Graphify graph before broad cross-file searches and corroborate in source.

Record one decision per candidate.

| Decision | Evidence |
| --- | --- |
| Integrate | Unique, coherent, still wanted and testable. Identify the smallest complete subset. |
| Already present | Reachable or equivalent behavior confirmed in the current default branch. |
| Preserve | Active, externally owned, dirty, ambiguous, unverifiable or blocked by a decision. |
| Obsolete | Proven superseded or irrelevant. Retain unmerged refs unless separately authorized. |

If no integration or synchronization is needed, skip the integration worktree, empty commits, redundant builds and pushes. Still run required checks, evaluate any authorized cleanup and verify the end state. A read-only audit ends with the inventory and proposed actions.

## Integrate and verify

1. Recheck the base and candidate tips. For changes, use a unique integration branch in a disposable worktree under a private temporary directory. Record both. Order stacked work from foundation to dependents and apply each change once.
2. Follow repository history conventions. Otherwise use a merge commit for a complete branch or cherry-pick coherent commits from a mixed one. Resolve conflicts using current contracts, source and tests. Preserve uncertain work and continue independent candidates.
3. Inspect each delta for reverts, secrets, generated drift and scope. Record source and resulting commits, method, conflicts and focused checks. Repair only clear integration defects.
4. Rebuild tracked outputs on the combined tree. Run required formatting, lint, types, tests, builds and real-surface checks. If a graph existed, run `graphify update .` and verify a scoped query after changes. A failed refresh blocks promotion.
5. Require clean integration state and passing gates. Recheck the live default and source tips before promotion. Reconcile movement and rerun affected checks. Never push a stale or partially validated result.

## Synchronize and clean

- Check automatic release, deployment and notification triggers before pushing or merging. If the destination would cause an unauthorized external action, preserve the verified candidate and report that specific boundary.
- Fast-forward the local default in its owning worktree only when safe. Preserve dirty or divergent local state. When authorized and fast-forwardable, push the verified commit directly with a normal non-force refspec. Respect local-only requests, unfamiliar remotes and branch protection. Use an authorized PR path when required, wait for required checks and confirm the actual merged result.
- Verify the remote default SHA and content independently before deleting anything. For each exact ref, recheck its tip, PRs, protection and worktree ownership. Retain any changed ref for fresh review. Protect default, long-lived, open-PR, checked-out and preserved branches.
- Prefer `git branch -d -- <name>` for confirmed ancestors. Force-delete a local non-ancestor only within authorized cleanup after recording its exact tip and proving full equivalence with multiple independent signals. Preserve it if its history still matters or ownership is unclear. Never use patterns or bulk force deletion.
- Remote deletion also requires explicit remote cleanup scope, user ownership, verified integration and no dependencies. Require deletion conditional on the inspected remote tip. If that cannot be guaranteed, preserve the ref.
- Remove only clean task-created worktrees and refs whose work is proven present on the promoted branch. Prune stale tracking refs and worktree metadata only after confirming no unique work or unavailable checkout depends on them.

## Finish

Recheck local and remote default SHAs, worktree status, pending Git operations, required checks and every original candidate. Lead with clean, verified and synchronized status separately. Include a compact per-ref table with evidence, method, cleanup action and preserved work, then conflicts and blockers. Explicitly identify local divergence or remaining temporary paths. Never claim complete integration with unaccounted work.

Follow [Council Review](../council-review/SKILL.md) before material findings or final delivery.
