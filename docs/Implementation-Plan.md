# Plan

Use Xcode Cloud to send successful Honkshool archives from main to the owner's internal TestFlight group.

## Scope
- In: Honkshool Cloud setup, private distribution, local metadata and operating notes.
- Out: External testers, App Store release, changes to the app or required GitHub checks.

## Action items
- [x] Check the shared scheme, CI workflow and docs/TestFlight.md.
- [x] Connect only Honkshool and advance Cloud numbering beyond build 1.
- [x] Verify the main branch trigger, internal archive and owner-only group in Apple’s workflow editor.
- [x] Verify a cloud build against main and check TestFlight processing on f930506. Manual run 3 passed archive and internal testing. TestFlight lists 1.0 (3) as Testing for Owner. The saved automatic trigger awaits the next main push.
- [x] Document the workflow and recovery in docs/TestFlight.md and docs/Development.md.
- [x] Keep generated cloud identifiers local and run tests/test_testflight.py and scripts/verify-repository.sh. Validate server-side behavior directly since repository tests cannot exercise Apple’s workflow.
- [x] Save the documentation branch without altering protected main.

## Open questions
- None
