# Verification and recovery

Maintainers · Reviewed December 20, 2026

Start with `./scripts/verify-repository.sh` at the repository root. It runs the portable Python tests and checks whitespace in staged and unstaged changes. For a committed branch, also run `git diff --check <base>...HEAD` using the reviewed base. Record the base and head, any local edits, test results, skips and unresolved risks together.

## Choose evidence for the change

| Change | Evidence to add |
| --- | --- |
| Guides and review instructions | Follow the affected links to the actual sections. Check commands, claims and examples against the current code. Update [status](Project-Overview.md), [architecture](Architecture.md) and the [decision log](Decision-Log.md) when affected, or explain why they still apply. |
| A bug or new behavior | Add a regression that exposes the bug or tests for the new behavior, including a failure case. Cover the boundary between components when a change crosses one. |
| iOS app, widget or resources | Use the [development guide](Development.md#verification) for focused iteration and run `./scripts/test-ios.sh` for the complete simulator suite. Exercise affected paths through setup, review, playback, recovery and History. |
| Dependencies, permissions, storage or signing | Review the source, version, update or migration risk and [data boundary](Privacy.md). Test compatibility and failure recovery with synthetic data. Keep credentials and local settings out of the diff. |

### Preview hosted checks

Use full commit IDs for the intended base and head. This previews the committed diff only. It does not run the jobs.

```sh
python3 scripts/ci-policy.py classify --event pull_request --base "$(git rev-parse origin/main)" --head "$(git rev-parse HEAD)"
```

Confirm `origin/main` is current first. The [CI policy](Development.md#ci) skips the iOS matrix only for a recognized documentation diff. For example, an ordinary edit to this guide qualifies. Changes to `AGENTS.md`, the PR template or tests select all three jobs. Drafts skip validation. A ready PR needs **Repository Verify**, the selected iOS jobs and **CI Verify** on the current revision. The unit job also builds an unsigned Release app for the simulator.

## What still needs a person

Use a signed iPhone for affected hardware behavior. Ask the tester before scheduling alarms. Keep raw observations private and report only redacted, build-specific outcomes.

| Risk | What to observe |
| --- | --- |
| Deadline and alarm | Follow [production alarm acceptance](Feasibility-Spike.md#production-nap-plan-alarm-acceptance). Record actual audio cutoff and an audible locked-screen alarm separately. Check that Stop preserves the alarm, explicit cancellation works, and partial history survives relaunch without autoplay. |
| Audio and routing | Use the [Gentle rain protocol](Feasibility-Spike.md#production-gentle-rain-acceptance-on-the-target-iphone). Listen through the narration transition and loop, try Lock Screen controls, and disconnect headphones to check for speaker spill and explicit resume. Keep [D-008](Decision-Log.md#open-acceptance-checks) open until the remaining observations are recorded. |
| Accessibility and everyday use | Use the [pending validation register](UX-Review-Acceptance.md#pending-validation-register) for physical operation, spoken VoiceOver and accessibility audit triage. A successful simulator run cannot close these checks. |

## Merge and recovery

1. Compare the reviewed head with the current PR and base. If a required hosted review is unavailable, record an independent local review as provisional. Keep the PR open until the hosted review returns and compare the findings. Recheck fixes on the updated head.
2. Resolve conflicts and blocking findings. Record reasons for deferrals. Missing evidence needed for stability blocks merge. Carry unrelated open product checks forward with their scope intact.
3. Review [internal TestFlight](TestFlight.md) and the live Apple workflow before merging, even for documentation. A main change can start an archive and internal distribution. Confirm the intended audience, approvals and recovery path. If the effect is uncertain, pause before triggering it.
4. Leave the merge decision to the maintainer. Afterward, verify the resulting revision and checks. Confirm any expected upload, processing and tester access separately. An archive alone cannot establish delivery or device acceptance.
5. If a regression appears, record the affected revision, last known good state and user impact. Prepare a focused fix or revert PR and repeat affected checks. Get explicit approval before rollback or distribution. Reverting source cannot recall a delivered build. Check pending builds and tester access before retrying. Protect local history and account for active alarms before replacing an installation.
