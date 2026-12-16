# Plan

Prepare a signed Honkshool Release archive and a repeatable internal TestFlight path so the owner can install beta builds on an iPhone.

## Scope
- In: App and widget versioning, privacy and encryption metadata, internal-only distribution settings, archive verification, installation guidance, and owner-only Apple delivery if authorized and available.
- Out: Public distribution, external testers, account agreements, changes to playback or alarm behavior, direct phone installation, and claims of device or accessibility acceptance.

## Action items
- [x] Review the shared scheme, targets, local signing setup, resource packaging, publication tests, and Apple distribution requirements against Getting Started, Development, Privacy, and UX Review Acceptance.
- [ ] Connect the app plist and generated widget plist to shared version and build settings without changing bundle IDs or the iOS deployment target.
- [ ] Package an app privacy manifest for local preferences and record the current use of system hashing for audio integrity.
- [ ] Configure Xcode export for TestFlight Internal Only with automatic signing and keep signed artifacts and credentials private.
- [ ] Add portable regressions for version consistency, packaged privacy declarations, and internal-only export. Run the focused tests, `./scripts/verify-repository.sh`, and the iOS simulator suite.
- [ ] Archive Release for generic iOS, inspect version propagation, app and widget signatures, icon, audio, and privacy payload, and identify any Apple account or provisioning blockers.
- [ ] Document first upload, subsequent builds, and safe iPhone installation in a TestFlight guide linked from README, the documentation index, Getting Started, Development, and Privacy.
- [ ] Verify the final diff, save the branch, and report archive, Apple processing, and invitation status separately. Only upload or create an app record with owner authorization.

## Open questions
- None
