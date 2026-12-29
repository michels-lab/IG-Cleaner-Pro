"""Guard the *published* update guidance against reserved candidate version drift."""
import json
from pathlib import Path
import re
import unittest
from release_artifact_policy import artifact_release_tag

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "release" / "distribution-manifest.json"
UPDATE_GUIDE = ROOT / "docs" / "UPDATE_AND_STATE_MIGRATION.md"
README = ROOT / "README.md"
COUNTS_GUIDE = ROOT / "docs" / "PROFILE_COUNTS_ROBOT.md"
DOCS_WORKFLOW = ROOT / ".github" / "workflows" / "release-docs-contract.yml"
APP_CI_WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"


class UpdateGuideContract(unittest.TestCase):
    def test_guide_uses_current_published_stable_not_reserved_candidate(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        stable = manifest["releasePolicy"]["currentStableRelease"]
        reserved = manifest["releasePolicy"]["nextRelease"]
        self.assertRegex(stable, r"^v\d+\.\d+$")
        self.assertRegex(reserved, r"^v\d+\.\d+$")
        self.assertNotEqual(stable, reserved)

        guide = UPDATE_GUIDE.read_text(encoding="utf-8")
        readme = README.read_text(encoding="utf-8")
        self.assertIn(f"Published stable: [{stable}]", guide)
        self.assertIn(f"https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/{stable}", guide)
        self.assertIn(f"Next reserved version: {reserved} (not published)", guide)
        self.assertIn(f"**{stable} — official stable GitHub release", readme)
        current_claims = re.findall(r"currently (v\d+\.\d+)", guide)
        self.assertGreaterEqual(len(current_claims), 2)
        self.assertEqual(set(current_claims), {stable},
                         "Update guide must not tell users an old or reserved version is currently shipped.")

    def test_readme_all_current_and_reserved_release_claims_match_manifest(self):
        """Catch stale owner-facing guidance, not just the first README banner."""
        policy = json.loads(MANIFEST.read_text(encoding="utf-8"))["releasePolicy"]
        stable = policy["currentStableRelease"]
        reserved = policy["nextRelease"]
        readme = README.read_text(encoding="utf-8")
        self.assertIn(
            f"**{stable} — official stable GitHub release",
            readme,
        )
        self.assertIn(
            f"https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/{stable}",
            readme,
        )
        claims = re.findall(
            r"(?m)\*\*Current published stable: (v\d+\.\d+)\. "
            r"Next reserved version: (v\d+\.\d+), not published\.\*\*$",
            readme,
        )
        self.assertEqual(claims, [(stable, reserved)])
        # Detect the historical stale one-line claim even if the valid
        # manifest-backed banner also exists elsewhere in the README.
        self.assertEqual(
            re.findall(r"(?im)\bcurrent published stable:\s*(v\d+\.\d+)", readme),
            [stable],
        )
        self.assertIn("Publication does not prove live Instagram Unfollow", readme)
        sync = (ROOT / "README_SYNC.md").read_text(encoding="utf-8")
        self.assertIn(f"Current published stable: **{stable}**", sync,
                      "Sync README may not advertise an obsolete stable release.")
        request = json.loads((ROOT / ".michelslab" / "release-request.json").read_text(encoding="utf-8"))
        if request.get("authorized") is True and request.get("status") in ("requested", "authorized"):
            self.assertEqual(request.get("tag"), reserved,
                "An authorized request must target exactly the next reserved release.")
            self.assertIn(
                f"next reserved development version **{reserved} is authorized for governed FINAL publication",
                sync)
            self.assertIn("only after exact-source gates pass", sync)
        else:
            self.assertIn(f"next reserved development version **{reserved} has no active technical release request", sync)
            self.assertIn("Permanent owner authorization remains active", sync)
        self.assertIn(f"https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/{stable}", sync)
        self.assertIn("docs/GRANADA_45_V12059_STABLE_RECEIPT_2026-10-23.md", readme)
        self.assertIn("docs/GRANADA_46_V12060_STABLE_RECEIPT_2026-10-23.md", readme)
        self.assertIn("owner tests only officially published installers", readme)
        self.assertNotIn(
            f"**{reserved} — official stable GitHub release",
            readme,
            "Do not advertise the reserved version as published before promotion.",
        )

    def test_published_stable_receipt_consumes_release_authorization(self):
        """Disallow accidentally re-publishing an already shipped stable."""
        policy = json.loads(MANIFEST.read_text(encoding="utf-8"))["releasePolicy"]
        request = json.loads(
            (ROOT / ".michelslab/release-request.json").read_text(encoding="utf-8")
        )
        if request.get("status") == "published":
            self.assertIs(request.get("authorized"), False)
            self.assertEqual(request.get("tag"), policy["currentStableRelease"])
            self.assertEqual(request.get("published_run"), policy["lastPublishedRun"])
            self.assertEqual(request.get("published_commit"), policy["lastPublishedCommit"])
            self.assertEqual(request.get("published_at"), policy["lastPublishedAt"])
            self.assertEqual(request.get("published_release_url"), policy["lastPublishedReleaseUrl"])
            self.assertIn("/releases/tag/", request["published_release_url"])
        else:
            self.assertTrue(request.get("authorized"))
            self.assertEqual(request.get("tag"), policy["nextRelease"])
            # Regression: an authorized NEXT release must not retain stale provenance
            # (run/SHA/date) from a release older than the current published stable.
            previous = request.get("previous_publication")
            if previous:
                self.assertEqual(previous.get("tag"), policy["currentStableRelease"])
                self.assertEqual(previous.get("run"), policy["lastPublishedRun"])
                self.assertEqual(previous.get("commit"), policy["lastPublishedCommit"])
                self.assertEqual(previous.get("published_at"), policy["lastPublishedAt"])
                self.assertEqual(previous.get("release_url"), policy["lastPublishedReleaseUrl"])

    def test_profile_counts_guide_uses_release_feed_not_obsolete_stable_claim(self):
        guide = COUNTS_GUIDE.read_text(encoding="utf-8")
        self.assertIn("releasePolicy.currentStableRelease", guide)
        self.assertIn("releasePolicy.nextRelease", guide)
        self.assertIn("official GitHub Releases", guide)
        self.assertIn("official published release", guide)
        self.assertNotIn("v120.48 Pending Requests batch fixes are still", guide)
        self.assertNotRegex(guide, r"current Windows guidance\s*\(v[0-9]+\.[0-9]+")
        self.assertIn("historical [v120.47 release]", guide)
        self.assertIn("not claims about the latest stable", guide)

    def test_readme_and_guides_trigger_lightweight_docs_contract(self):
        gate = DOCS_WORKFLOW.read_text(encoding="utf-8")
        for tracked_path in (
            "README.md",
            "README_SYNC.md",
            "docs/UPDATE_AND_STATE_MIGRATION.md",
            "docs/PROFILE_COUNTS_ROBOT.md",
            "release/distribution-manifest.json",
            ".michelslab/release-request.json",
            "docs/GRANADA_40_V12058_STABLE_RECEIPT_2026-10-23.md",
            "docs/GRANADA_45_V12059_STABLE_RECEIPT_2026-10-23.md",
            "docs/GRANADA_46_V12060_STABLE_RECEIPT_2026-10-23.md",
            "tests/test_update_docs_contract.py",
            ".github/workflows/release-docs-contract.yml",
        ):
            with self.subTest(tracked_path=tracked_path):
                self.assertEqual(gate.count(f"      - '{tracked_path}'"), 2)
        self.assertIn("pull_request:", gate)
        self.assertIn("push:", gate)
        self.assertIn("python3 -m unittest discover -s tests -p 'test_update_docs_contract.py' -v", gate)
        self.assertIn("timeout-minutes: 5", gate)
        self.assertIn("contents: read", gate)

        # A documentation-only edit must not start all heavyweight Android,
        # Windows, browser, database and production signing CI jobs.
        app_ci_triggers = APP_CI_WORKFLOW.read_text(encoding="utf-8").split("jobs:", 1)[0]
        self.assertNotIn("      - 'README.md'", app_ci_triggers)
        self.assertNotIn("      - 'docs/PROFILE_COUNTS_ROBOT.md'", app_ci_triggers)

    def test_publishing_and_device_qa_are_not_conflated_with_candidate_builds(self):
        guide = UPDATE_GUIDE.read_text(encoding="utf-8")
        self.assertIn("does not authorize a release", guide)
        self.assertIn("official installed published release", guide)
        self.assertIn("not the candidate asset names", guide)
        self.assertIn("browser origin", guide)
        self.assertIn("idempotently", guide)


class ReleaseArtifactStateRegression(unittest.TestCase):
    """Negative fixtures: never equate the reserved NEXT tag with shipped artifacts."""

    def setUp(self):
        self.manifest = {"releasePolicy": {
            "currentStableRelease": "v120.62",
            "nextRelease": "v120.63",
            "lastPublishedRun": 40121318686,
            "lastPublishedCommit": "tagged-source-sha",
            "lastPublishedAt": "2026-10-24T18:44:16Z",
            "lastPublishedReleaseUrl": "https://github.com/example/app/releases/tag/v120.62",
        }}
        self.published = {
            "authorized": False, "status": "published",
            "tag": "v120.62", "version": "120.62",
            "published_run": 40121318686,
            "published_commit": "tagged-source-sha",
            "published_at": "2026-10-24T18:44:16Z",
            "published_release_url": "https://github.com/example/app/releases/tag/v120.62",
        }

    def test_consumed_request_checks_current_published_binary_not_reserved_next(self):
        self.assertEqual(artifact_release_tag(self.manifest, self.published), "v120.62")

    def test_next_authorized_release_checks_new_binary(self):
        proposed = {
            "authorized": True, "status": "requested",
            "tag": "v120.63", "version": "120.63",
        }
        self.assertEqual(artifact_release_tag(self.manifest, proposed), "v120.63")

    def test_mislabeled_binaries_or_inconsistent_provenance_are_rejected(self):
        wrong_tag = {**self.published, "tag": "v120.63", "version": "120.63"}
        with self.assertRaises(ValueError):
            artifact_release_tag(self.manifest, wrong_tag)
        wrong_run = {**self.published, "published_run": 39983124380}
        with self.assertRaises(ValueError):
            artifact_release_tag(self.manifest, wrong_run)
        wrong_candidate = {"authorized": True, "status": "requested",
                           "tag": "v120.62", "version": "120.62"}
        with self.assertRaises(ValueError):
            artifact_release_tag(self.manifest, wrong_candidate)

    def test_unauthorized_ambiguous_or_identical_next_release_fails_closed(self):
        with self.assertRaises(ValueError):
            artifact_release_tag(self.manifest, {"authorized": False, "status": "requested"})
        with self.assertRaises(ValueError):
            artifact_release_tag(
                {"releasePolicy": {**self.manifest["releasePolicy"], "nextRelease": "v120.62"}},
                self.published,
            )


if __name__ == "__main__":
    unittest.main()
