# Internal TestFlight

Use this path to install Honkshool on the owner's iPhone without a cable or an Xcode Run. Each build needs an Apple upload, processing, and access through an internal tester group. There is no public invitation link.

## Install on an iPhone

1. On an iPhone running iOS 26 or later, install [TestFlight from Apple](https://apps.apple.com/app/testflight/id899247664).
2. Before replacing an Xcode build, stop playback and separately cancel any Nap Plan and Feasibility Lab alarms. Check their displayed status. Keep the existing app installed. Both builds use the same identifier, so plan for replacement. [Listening history is local](Privacy.md#retention-removal-and-reset-limits) and preservation across installation methods is unverified.
3. Open Apple's invitation on the phone, follow **View in TestFlight**, then tap **Accept** and **Install**. If already enrolled, find Honkshool in TestFlight and tap **Install** or **Update**. If it is missing, check [tester access](#give-only-the-owner-access).
4. While awake, check **History**, listen briefly with **Wake alarm** off, and confirm **Stop playback** works. Test real alarms separately with the [device checklist](Feasibility-Spike.md#minimal-physical-device-acceptance). Stopping audio leaves scheduled alarms active.

[Apple allows up to 90 days per build](https://testflight.apple.com/), starting at upload. Upload and assign a newer build before expiration. Automatic updates on the phone only install builds available to that tester.

## Give only the owner access

1. In [App Store Connect](https://appstoreconnect.apple.com/apps), open **Honkshool → TestFlight**. Wait for the iOS build to finish processing. If Apple reports **Missing Compliance**, review [the current declarations](Privacy.md#distribution-declarations) against the actual build and resolve the prompt.
2. Under **Internal Testing**, use an owner-only group or create one with **+**. Leave automatic distribution off for manual selection. Check the membership of existing groups before assigning builds.
3. Choose **Add Builds**, select the build, and enter the requested testing notes. For example, “Try both offline sessions, check the transition to rain or silence, and confirm History after stopping. Check alarm scheduling and cancellation separately while awake.”
4. Choose **Invite Testers** and add only the owner's App Store Connect user. Confirm that the group contains the intended build and one tester. For a missing invitation, verify the user has access to the app and check the invitation status before resending.

Apple documents [internal testers and build assignment](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers/). The internal-only setting blocks external testing and public release for that build. Group membership determines who can actually install it. The [pending device and accessibility checks](UX-Review-Acceptance.md#pending-validation-register) remain open for an unsupervised trial.

## Automatic uploads from main

In App Store Connect, open **Xcode Cloud → Honkshool → Workflows → Main to TestFlight**. Apple stores the workflow separately from the GitHub Actions checks. A change to any file on `main` starts a build, including a documentation-only merge. Feature branch pushes and pull requests do not automatically upload builds. Keep auto-cancellation off to retain successive merges.

1. Check **Builds** for the merged commit. The **Archive** action should use the shared **Honkshool** iOS scheme and **TestFlight (Internal Testing Only)** distribution.
2. Check the TestFlight internal post-action targets only **Owner**. Verify membership before adding anyone to this group. After processing, confirm the build under **TestFlight → Owner → Builds**.
3. On the phone, accept the invitation once. Enable automatic updates in TestFlight or choose **Update** when a new build appears.

If a build fails, check the failed action's logs and look for an existing TestFlight upload before retrying. Choose `main` when using **Start Build**. The manual picker also allows other branches, and a successful manual run distributes its selected branch to Owner.

Cloud numbers builds sequentially. After a manual upload, check **Settings → Build Number** in Xcode Cloud and advance the next number above any already uploaded build if necessary. To pause uploads, deactivate the workflow and check for builds already in progress.

## Prepare the next build

Use these manual steps only when Cloud distribution is unavailable.

Use an Apple Developer Program team with [upload access](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/) and configure [private signing](Getting-Started.md#install-a-development-build-on-an-iphone) for both targets. The shared scheme archives **Release** for a generic iOS device. No phone connection is needed.

- Reuse the Honkshool iOS record for `com.joshuawyadao.Honkshool`. The embedded `com.joshuawyadao.Honkshool.AlarmWidget` extension needs signing under the same team. It ships inside the app.
- For a first upload under a different identifier, [create the app record](https://developer.apple.com/help/app-store-connect/create-an-app-record/add-a-new-app/) or verify Xcode's registration prompt. If Xcode asks to register an existing app again, check the team and identifier before proceeding.
- Run the [repository and simulator checks](Development.md#verification). Check that no other internal group has automatic distribution enabled if the build is intended only for the owner.
- The project supplies `MARKETING_VERSION` and `CURRENT_PROJECT_VERSION` to both targets. Use a fresh build number for each upload. Xcode can manage numbering at upload, so record the final version and build shown in TestFlight with the source commit.

In Xcode, select the **Honkshool** scheme and **Any iOS Device**, then **Product → Archive**. In **Window → Organizer → Archives**, select the new archive, choose **Distribute App → TestFlight Internal Only**, and verify the name, version, and team. After upload, [assign the processed build](#give-only-the-owner-access).

### Command-line alternative

From the repository root, this creates a local archive in an ignored directory. Automatic provisioning can contact Apple to update signing assets.

```sh
mkdir -p outputs
release_dir=$(mktemp -d "$PWD/outputs/testflight.XXXXXX")
xcodebuild -project Honkshool.xcodeproj -scheme Honkshool \
  -configuration Release -destination 'generic/platform=iOS' \
  -archivePath "$release_dir/Honkshool.xcarchive" \
  -allowProvisioningUpdates archive
```

Only after a successful archive, run this separate **upload** command in the same shell to send the build to Apple. Use either Organizer or this command once per build.

```sh
xcodebuild -exportArchive -archivePath "${release_dir:?}/Honkshool.xcarchive" \
  -exportOptionsPlist Config/TestFlightExportOptions.plist \
  -exportPath "$release_dir/export" -allowProvisioningUpdates
```

[The export settings](../Config/TestFlightExportOptions.plist) select automatic signing, Xcode-managed build numbering, and internal-only upload. No credentials or team ID belong in this file. Keep archives, exports, and distribution logs private.
