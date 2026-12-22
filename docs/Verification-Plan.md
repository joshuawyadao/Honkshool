# Verification plan

Make Honkshool easier to verify and hand off by connecting contributor guidance to the existing test, device and release evidence.

## Scope
- In: Agent and contributor navigation, review checklist, change-specific verification, recovery guidance and focused guide regressions in the existing repository gate.
- Out: App, resources, signing, workflow and CI policy changes, edits to other branches, publication and distribution.

## Action items
- [x] Check the base, pending changes, current docs and unmodified repository tests.
- [x] Add focused tests for guide navigation, including the physical acceptance anchors and the real CI classifier on review paths.
- [x] Link the existing status, design, architecture, verification and decision records from AGENTS.md, CONTRIBUTING.md and docs/README.md.
- [x] Add docs/Verification.md and update the PR template with evidence, review, privacy, device limits, release effects and recovery.
- [x] Retain this checklist in docs/Verification-Plan.md and restore the prior task plan to avoid overlapping pending work.
- [x] Run targeted tests, ./scripts/verify-repository.sh, link and whitespace checks, and classify the committed changes.
- [x] Check an isolated simulator and unsigned build where available. Distinguish missing hardware evidence from automated results.
- [x] Compare pending branch conflicts before and after and review the final local diff before any publication.

## Open questions
- None
