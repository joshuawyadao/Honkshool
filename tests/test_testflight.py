"""Portable checks for the app bundle's TestFlight distribution contract."""

from __future__ import annotations

import plistlib
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "Honkshool.xcodeproj/project.pbxproj"


class TestFlightConfigurationTests(unittest.TestCase):
    def test_app_and_widget_share_release_version_settings(self) -> None:
        project = PROJECT.read_text(encoding="utf-8")
        app_info = plistlib.loads((ROOT / "Honkshool/Resources/Info.plist").read_bytes())

        self.assertEqual(app_info["CFBundleShortVersionString"], "$(MARKETING_VERSION)")
        self.assertEqual(app_info["CFBundleVersion"], "$(CURRENT_PROJECT_VERSION)")
        configurations = re.findall(
            r"buildSettings = \{(.*?)\};\s*name = (Debug|Release);", project, re.DOTALL
        )
        shared = {}
        widget = []
        for settings, name in configurations:
            versions = dict(re.findall(r"(MARKETING_VERSION|CURRENT_PROJECT_VERSION) = ([^;]+);", settings))
            if "PRODUCT_BUNDLE_IDENTIFIER" not in settings:
                shared[name] = versions
                continue
            self.assertFalse(versions, "Targets should inherit the project versions")
            if "INFOPLIST_FILE = HonkshoolAlarmWidget/Info.plist;" in settings:
                widget.append(name)
                self.assertIn("GENERATE_INFOPLIST_FILE = YES;", settings)

        self.assertCountEqual(widget, ["Debug", "Release"])
        self.assertEqual(set(shared["Release"]), {"MARKETING_VERSION", "CURRENT_PROJECT_VERSION"})
        self.assertEqual(shared["Debug"], shared["Release"])

    def test_privacy_manifest_is_packaged_for_app_preferences(self) -> None:
        project = PROJECT.read_text(encoding="utf-8")
        privacy = plistlib.loads(
            (ROOT / "Honkshool/Resources/PrivacyInfo.xcprivacy").read_bytes()
        )

        self.assertIs(privacy["NSPrivacyTracking"], False)
        self.assertEqual(privacy["NSPrivacyCollectedDataTypes"], [])
        self.assertEqual(
            privacy["NSPrivacyAccessedAPITypes"],
            [
                {
                    "NSPrivacyAccessedAPIType": "NSPrivacyAccessedAPICategoryUserDefaults",
                    "NSPrivacyAccessedAPITypeReasons": ["CA92.1"],
                }
            ],
        )
        resources = re.findall(
            r"isa = PBXResourcesBuildPhase;.*?files = \((.*?)\);", project, re.DOTALL
        )
        app_resources = [files for files in resources if "PreparedCatalog.json in Resources" in files]
        self.assertEqual(len(app_resources), 1)
        self.assertIn("PrivacyInfo.xcprivacy in Resources", app_resources[0])

    def test_export_is_internal_only_and_has_no_personal_team(self) -> None:
        options = plistlib.loads(
            (ROOT / "Config/TestFlightExportOptions.plist").read_bytes()
        )

        self.assertEqual(options["method"], "app-store-connect")
        self.assertEqual(options["destination"], "upload")
        self.assertIs(options["testFlightInternalTestingOnly"], True)
        self.assertEqual(options["signingStyle"], "automatic")
        self.assertIs(options["manageAppVersionAndBuildNumber"], True)
        self.assertNotIn("teamID", options)
        app_info = plistlib.loads((ROOT / "Honkshool/Resources/Info.plist").read_bytes())
        self.assertIs(app_info["ITSAppUsesNonExemptEncryption"], False)


if __name__ == "__main__":
    unittest.main()
