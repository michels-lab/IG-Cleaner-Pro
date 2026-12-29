"""Regression: Double Check availability is read-only and explicit, not age or count failure."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from profile_counts_robot import collect_visible_counts, read_results, save_results


class Locator:
    def __init__(self, text="", count=0):
        self.text, self.n = text, count
        self.first = self
    def count(self):
        return self.n
    def inner_text(self, **kwargs):
        return self.text
    def get_attribute(self, name):
        return self.text


class Page:
    def __init__(self, body="", header="", url="https://www.instagram.com/target/"):
        self.body, self.header, self.url = body, header, url
    def goto(self, *args, **kwargs):
        pass
    def wait_for_timeout(self, *args):
        pass
    def locator(self, selector):
        return {
            "body": Locator(self.body, 1),
            "header": Locator(self.header, bool(self.header)),
        }.get(selector, Locator())


class AvailabilityContract(unittest.TestCase):
    def test_explicit_unavailable_and_no_counts_differ(self):
        self.assertEqual(collect_visible_counts(Page("Sorry, this page isn't available"), "target", strict_availability=True), ("unavailable", None))
        self.assertEqual(collect_visible_counts(Page("Profile"), "target", strict_availability=True), ("error", None))
        self.assertEqual(collect_visible_counts(Page("Profile"), "target"), ("unavailable", None))

    def test_redirect_not_evidence(self):
        self.assertEqual(collect_visible_counts(Page("Sorry, this page isn't available", url="https://www.instagram.com/other/"), "target", strict_availability=True), ("error", None))

    def test_valid_counts_and_no_mutation(self):
        status, counts = collect_visible_counts(Page(header="12 followers 34 following"), "target", strict_availability=True)
        self.assertEqual(status, "ok")
        self.assertEqual(counts[:2], (12, 34))

    def test_modal_default_hidden_and_shared_navigation_exit(self):
        for path in (ROOT / "index.html", ROOT / "desktop/ig_cleaner_pro_v120_27_synced_companion.html"):
            html = path.read_text(encoding="utf-8")
            self.assertIn("#extraFocusModal:not(.show){display:none!important}", html)
            self.assertIn("closeExtraFocusModal();closeSafeFocusPopup();", html)
            self.assertIn('class="safe-focus-head"><div><h3 id="extraFocusTitle"', html)

    def test_availability_is_distinct_from_review_ledger_and_counts(self):
        ui = (ROOT / "desktop/ig_cleaner_pro_v120_27_synced_companion.html").read_text(encoding="utf-8")
        bridge = (ROOT / "tools/profile_counts_bridge.py").read_text(encoding="utf-8")
        self.assertIn("v96NoMeSigueRowsForRecheck('double',false,observed)", ui)
        self.assertIn("assertDoubleAvailabilityTargets(availability)", ui)
        self.assertIn("double-check-availability.csv", bridge)
        self.assertIn("strict_availability=True", bridge)
        self.assertIn("collection_cycle_path(candidate_path, audit_mode, users)", bridge)
        self.assertIn("save_results(evidence_file", bridge)


if __name__ == "__main__":
    unittest.main()
