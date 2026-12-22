# Plan

Restore a reproducible preparation environment for offline Kokoro narration with the patched Transformers release.

## Scope
- In: macOS arm64 Python 3.11 package pins and hashes, a repeatable dependency check, and the audio preparation guide.
- Out: App behavior, bundled audio, historical provenance, device testing, signing and releases.

## Action items
- [ ] Confirm the clean install conflict between Transformers, Hub and Tokenizers.
- [ ] Resolve compatible distributions with minimal changes to the existing lock and verify every hash.
- [ ] Check a clean install, package consistency and offline imports. Add a repeatable check for incompatible updates.
- [ ] Exercise the renderer with verified inputs and fresh destinations and compare observed output with the bundled reference.
- [ ] Update docs/Audio-Preparation.md with current validation, previous evidence and recovery limits.
- [ ] Run the repository checks and review the public diff and hosted CI before any merge.

## Open questions
- None
