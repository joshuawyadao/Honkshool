# Working on Honkshool

Maintainers · Reviewed December 20, 2026

Start with the [README](README.md) and [contributor guide](CONTRIBUTING.md). Confirm the checkout, branch, local edits, base and intended revision. Use a focused branch from current main for new work. Preserve unrelated worktrees, private configuration and pending changes.

| Question | Source |
| --- | --- |
| What works, and what still needs evidence? | [Current state](docs/Project-Overview.md), [roadmap](docs/Project-Implementation-Plan.md) and [acceptance register](docs/UX-Review-Acceptance.md#pending-validation-register) |
| Where does this change belong? | [Architecture](docs/Architecture.md), [planning and playback contracts](docs/Nap-Planning-Domain.md) and [privacy](docs/Privacy.md) |
| Why was it built this way? | [Decision log](docs/Decision-Log.md) and [implementation walkthrough](docs/Project-Catchup.md) |
| What needs to pass? | [Verification and recovery](docs/Verification.md) and [development commands](docs/Development.md#verification) |

## Design direction

For any current or future app UI work, follow the owner's approved [Quiet curiosity design language](docs/Design-Language.md) by default unless the owner explicitly requests a different direction. Keep the Rest-first, calm bedtime flow, semantic colors and shared components, accessible native controls, and honest playback/alarm states. The [approved screen atlas](design/quiet-curiosity/screen-atlas.html) is a visual reference; its future concepts do not imply implemented capabilities.

## Working agreement

- Use the smallest useful review team. For timing, AlarmKit, audio routing, local history or signing changes, involve an independent reviewer familiar with the affected Apple platform contract. Give reviewers the exact revision, scope and a specific check. Keep edits disjoint. The lead reconciles findings and owns Git operations.
- Use synthetic fixtures. Keep listening records, trial notes, signing material, device identifiers and diagnostic logs private. Never enable hardware tests or schedule real alarms as part of routine verification.
- Run `./scripts/verify-repository.sh` from the root. Check changed behavior against the implementation and report the commands run, skips and remaining device evidence. Ask for help if permissions or evidence are missing.
- Update the relevant guides in the same PR. Leave merge, distribution and rollback decisions to the maintainer. Never push directly to main.
