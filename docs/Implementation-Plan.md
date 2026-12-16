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
- [ ] Run the iOS simulator suite and record any device-only skips or failures.
- [x] Archive Release for generic iOS, inspect version propagation, app and widget signatures, icon, audio, and privacy payload, and identify any Apple account or provisioning blockers.
- [ ] Document first upload, subsequent builds, and safe iPhone installation in a TestFlight guide linked from README, the documentation index, Getting Started, Development, and Privacy.
- [ ] Use the owner's authorization to create the app record if needed, upload for internal testing, and make the build available only to the owner where access permits.
- [ ] Verify the final diff, save the branch, and report archive, Apple processing, and invitation status separately.

## Open questions
- None
