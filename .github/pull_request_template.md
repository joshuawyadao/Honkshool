## What changed

<!-- Describe the user-visible outcome and keep the pull request focused. -->

## Privacy, security, and compatibility

<!-- Note data, permission, network, credential, dependency, migration, or compatibility implications. Write "None" when not applicable. -->

## Verification

<!-- See docs/Verification.md. Give the tested revision, commands, results, skips and gaps. Distinguish simulator evidence from observations on a signed device. -->

- [ ] I ran `./scripts/verify-repository.sh`, or explained why it was not applicable.
- [ ] For iOS changes, I ran `./scripts/test-ios.sh`, or explained why it was not applicable.
- [ ] I added or updated tests for behavior changes, or this change does not affect executable behavior.
- [ ] I updated affected guides, status and decisions, or explained why they are unchanged.
- [ ] I excluded credentials, personal data, private configuration, logs, and generated artifacts.
- [ ] I documented known limitations or follow-up work.

## Release impact and recovery

<!-- What could a merge build or distribute, and to whom? Describe recovery for consequential changes. Keep identifiers, signing details and private logs out of the PR. -->

## Before merge

- [ ] Independent review covers the latest revision, blockers and discussions are resolved, and any deferrals are recorded.
- [ ] CI Verify passed and required manual checks have evidence. The maintainer makes the final merge decision.
