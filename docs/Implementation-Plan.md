# Plan

Prepare a signed Honkshool Release archive and a repeatable internal TestFlight path so the owner can install beta builds on an iPhone.

## Scope
- In: App and widget versioning, privacy and encryption metadata, internal-only distribution settings, archive verification, installation guidance, and owner-only Apple delivery, including creating the Honkshool app record if needed.
- Out: Public distribution, external testers, account agreements, changes to playback or alarm behavior, direct phone installation, and claims of device or accessibility acceptance.

## Action items
- [x] Review the shared scheme, targets, local signing setup, resource packaging, publication tests, and Apple distribution requirements against Getting Started, Development, Privacy, and UX Review Acceptance.
- [x] Connect the app plist and generated widget plist to shared version and build settings without changing bundle IDs or the iOS deployment target.
- [x] Package an app privacy manifest for local preferences and record the current use of system hashing for audio integrity.
- [x] Configure Xcode export for TestFlight Internal Only with automatic signing and keep signed artifacts and credentials private.
- [x] Add portable regressions for version consistency, packaged privacy declarations, and internal-only export. Run the focused tests and `./scripts/verify-repository.sh`.
- [x] Run the iOS 26.5 simulator unit tests. 233 passed and five physical-device tests skipped.
- [x] Verify the final simulator UI result. 57 UI tests passed and one device-only test skipped. Across both suites, 290 tests passed, six skipped, and none failed.
- [x] Archive Release for generic iOS, inspect version propagation, app and widget signatures, icon, audio, and privacy payload, and identify any Apple account or provisioning blockers.
- [x] Confirm a separate unsigned Release build propagates version and build overrides to both targets.
- [x] Document first upload, subsequent builds, and safe iPhone installation in a TestFlight guide linked from README, the documentation index, Getting Started, Development, and Privacy.
- [x] Create the Honkshool app record and upload 1.0 (1) through Organizer with TestFlight Internal Only selected. Xcode reported no upload warnings or errors.
- [x] Confirm processing and assign the build to the Owner internal group with manual distribution. App Store Connect showed Testing, one build, and one invited tester. The invitation arrived. Installation and physical acceptance remain unverified.
- [x] Check the branch diff and all 83 repository tests before saving. Keep archives, credentials, and logs private.

## Open questions
- None
