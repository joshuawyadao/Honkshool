"""Keep the contributor entry points and evidence links usable after doc moves."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReviewGuideTests(unittest.TestCase):
    def test_entry_points_link_to_the_review_guide(self):
        for page in ("AGENTS.md", "CONTRIBUTING.md", "docs/README.md"):
            with self.subTest(page=page):
                source = ROOT / page
                target = (ROOT / "docs/Verification.md").relative_to(source.parent)
                self.assertIn(f"]({target.as_posix()})", source.read_text(encoding="utf-8"))

    def test_manual_evidence_links_land_on_the_intended_sections(self):
        # These links use simple ASCII headings. The publication gate checks
        # file paths, but a renamed section can silently lose its fragment.
        guide = (ROOT / "docs/Verification.md").read_text(encoding="utf-8")
        sections = (
            ("Decision-Log.md", "Open acceptance checks"),
            ("Feasibility-Spike.md", "Production Nap Plan alarm acceptance"),
            ("Feasibility-Spike.md", "Production Gentle rain acceptance on the target iPhone"),
            ("UX-Review-Acceptance.md", "Pending validation register"),
        )
        for page, heading in sections:
            with self.subTest(page=page, heading=heading):
                fragment = heading.lower().replace(" ", "-")
                self.assertIn(f"]({page}#{fragment})", guide)
                source = (ROOT / "docs" / page).read_text(encoding="utf-8")
                headings = re.findall(r"^#{1,6} +(.+)$", source, re.MULTILINE)
                self.assertEqual(headings.count(heading), 1, heading)
