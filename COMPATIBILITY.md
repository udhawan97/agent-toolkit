# Compatibility

| Surface | Minimum policy | Last verified | Status |
| --- | --- | --- | --- |
| Codex CLI | Must expose `codex plugin marketplace` and `codex plugin add` | 0.180.0-alpha.5 on 2026-12-23 | Pass |
| Claude Code | Must expose `claude plugin marketplace`, `install`, and `validate` | 2.1.214 on 2026-12-23 | Pass |
| macOS | At least one supported client. Launcher can install missing Git/Python with Homebrew. | Local core install, update, doctor, discovery and uninstall in isolated homes on 2026-12-23 | Pass |
| Linux | At least one supported client; launcher supports `apt`, `dnf`, `pacman`, `apk`, and `zypper` for missing Git/Python | Package and POSIX launcher validation configured in CI; native upstream lifecycle pending | Planned |
| Windows | At least one supported client; launcher supports `winget` for missing Git/Python | Package and PowerShell launcher validation configured in CI; native upstream lifecycle pending | Planned |

Native client behavior is a release gate. Filesystem validation alone does not prove fresh-session discovery.

The 2026-12-23 working tree passed local core installation and update in isolated macOS homes. The Codex app server listed all 15 skills without parsing errors. Claude Code listed the same 15 skills. Installed files matched their respective packages, including explicit invocation controls. Both clients passed doctor and removed the test installations and managed guidance.

Claude native validation and the [standalone Codex validator](docs/TROUBLESHOOTING.md#native-validation-is-skipped) both passed on macOS. Codex CLI 0.180.0-alpha.5 did not bundle the validator. The standalone check used the plugin contract from `openai/codex@985cf47a4eb6` with PyYAML 6.0.3.

The optional `dev-review` progress fields are backward compatible with schema-3 ledgers. A baseline is required for a comparable score change. Git worktree detection uses status and metadata as a warning of stale evidence. Verify the actual candidate manifest separately. The macOS cleanup helper requires a fresh, owner-only preview for each apply attempt, including retries.

The local core check excludes authenticated skill invocation, native Windows and Linux clients, upstream packages and promotion of an exact published commit.

Hallmark, the three Vercel frontend skills, and the opt-in scheduler are new 0.3 candidate surfaces. The tracked-skill install, repeat update, receipt comparison, and doctor paths passed in isolated Codex and Claude homes against the current upstream commits on 2026-08-30. Scheduler configuration and platform command generation are covered by repository tests; a complete recommended-profile rerun and native scheduler activation check are still required before promotion.

The earlier 0.2.0 expanded-profile lifecycle additionally covered toolkit-managed Graphify 0.9.50 discovery in both configured agent homes, every Matt Pocock skill at the exact fetched commit (37 at that verification), Diagram Design, Ponytail, Understand Anything, five OpenAI essentials through the verified standalone adapter, ten Anthropic essentials, checksum-verified Obscura installation, both MCP registrations, and preservation of upstream packages. That complete expanded lifecycle has not yet been rerun against the exact 0.3.0 candidate tree.

Account authentication, provider service availability, and authenticated skill invocation remain outside automatic installation proof.
