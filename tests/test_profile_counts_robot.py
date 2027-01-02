import csv
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from tools.profile_counts_instagram import (
    user_from_href, own_profile_from_anchors,
    write_following_cache, read_following_cache,
    expected_following_count, reconcile_following_discovery
)

from tools.profile_counts_robot import (
    parse_number, parse_profile_counts, read_queue, read_results, save_results,
    valid_username,
)

class InstagramVisibleDiscoveryTests(unittest.TestCase):
    def test_profile_identity_must_come_from_labeled_nav(self):
        self.assertEqual(own_profile_from_anchors([
            {"href":"/random/", "text":"Photo by"},
            {"href":"/myinstagram/", "aria":"Perfil", "in_navigation":True},
        ]),"myinstagram")
        self.assertIsNone(own_profile_from_anchors([
            {"href":"/random/", "text":"Photo by"}
        ]))
        self.assertIsNone(own_profile_from_anchors([
            {"href":"/friend/", "text":"Visit my profile"},
            {"href":"/someone/", "aria":"Profile picture outside nav"}
        ]),"Non-navigation links may not identify the logged-in account")
        self.assertEqual(own_profile_from_anchors([
            {"href":"/owner.name/", "in_navigation":True, "image_alt":"owner.name's profile picture"},
            {"href":"/random/", "image_alt":"random's profile picture"}
        ]),"owner.name")
        self.assertIsNone(own_profile_from_anchors([
            {"href":"/friend/", "image_alt":"friend's profile picture"}
        ]),"Feed pictures are never proof of active account")
        self.assertIsNone(own_profile_from_anchors([
            {"href":"/user1/", "aria":"Profile", "in_navigation":True},
            {"href":"/user2/", "aria":"Profile", "in_navigation":True}
        ]))

    def test_following_urls_reject_non_profile_paths(self):
        self.assertEqual(user_from_href("/friend.user/"),"friend.user")
        for value in ("/p/photo/", "/explore/", "/direct/inbox/",
                      "/accounts/login/", "https://example.org/not-instagram/"):
            self.assertIsNone(user_from_href(value))

    def test_visible_following_exact_count_required_for_completion(self):
        self.assertEqual(expected_following_count("Following 11,869"), 11869)
        self.assertEqual(expected_following_count("1.234 seguidos"), 1234)
        self.assertEqual(expected_following_count("Following"), None)
        self.assertEqual(expected_following_count("11.8K Following"), None)
        self.assertEqual(expected_following_count("12,3 mil seguidos"), None)

    def test_partial_following_resume_preserves_cached_checkpoint(self):
        previous = ["old.friend", "still.friend", "@still.friend"]
        observed = ["still.friend", "new.friend"]
        self.assertEqual(reconcile_following_discovery(previous, observed, False),
                         ["old.friend", "still.friend", "new.friend"])
        self.assertEqual(reconcile_following_discovery(previous, observed, True),
                         ["still.friend", "new.friend"])
        self.assertEqual(reconcile_following_discovery(previous, [], False),
                         ["old.friend", "still.friend"])
        self.assertEqual(reconcile_following_discovery(previous, [], True), [])

    def test_following_cache_keeps_instagram_separate(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"following.json"
            write_following_cache(path,"owner1",["one","one","@two"],False)
            self.assertEqual(read_following_cache(path,"owner1"),["one","two"])
            self.assertEqual(read_following_cache(path,"owner2"),[])


class ProfileCountsRobotTests(unittest.TestCase):
    def test_valid_http_prefix_usernames_are_not_mistaken_for_urls(self):
        # Reported v120.46 failure: a legitimate username beginning 'http'
        # was misread as a web URL and rejected during staged upload.
        for handle in ("http.cat", "http", "httpshop", "http__user", "HTTP.profile", "@http.user"):
            expected = handle.lstrip("@").lower()
            self.assertEqual(valid_username(handle), expected)
        self.assertEqual(valid_username("https://www.instagram.com/http.cat/"), "http.cat")
        self.assertIsNone(valid_username("https://example.com/http.cat/"))

    def test_visible_meta_english(self):
        self.assertEqual(parse_profile_counts(
            "999 Posts, 1,234 Followers, 567 Following - See Instagram photos"), (1234, 567, False))
    def test_visible_header_spanish(self):
        self.assertEqual(parse_profile_counts("123 publicaciones\n1.234 seguidores\n56 seguidos"), (1234, 56, False))
    def test_abbreviations_are_flagged_approximate(self):
        self.assertEqual(parse_profile_counts("12.3K followers and 3.5K following"), (12300, 3500, True))
        self.assertEqual(parse_profile_counts("12,3 mil seguidores, 222 seguidos"), (12300, 222, True))
    def test_missing_is_not_fake_zero(self):
        self.assertIsNone(parse_profile_counts("Posts only"))
        self.assertIsNone(parse_profile_counts("Private account • Follow to see photos"))
        self.assertEqual(parse_profile_counts("0 followers, 0 following"), (0, 0, False))
    def test_number_rejects_invalid(self):
        self.assertIsNone(parse_number("approx 33"))
        self.assertEqual(parse_number("1.234"), (1234, False))
    def test_input_validation(self):
        self.assertEqual(valid_username("@real.user"), "real.user")
        self.assertEqual(valid_username("https://www.instagram.com/Some_Name/"), "some_name")
        self.assertIsNone(valid_username("https://example.com/Some_Name"))
        self.assertIsNone(valid_username("../../private"))
    @staticmethod
    def _record(username, followers="23"):
        return dict(username=username, followers=followers, following="45",
                    checked_at="2026-10-11T00:00:00+00:00",
                    source="visible", status="ok", approximate="false")

    def test_stale_latest_index_cannot_overwrite_a_newer_restore(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            save_results(path, {"one": self._record("one")})
            old = read_results(path)
            newer = {"one": self._record("one", "99"), "two": self._record("two")}
            save_results(path, newer, expected=old)
            before = path.read_bytes()
            with self.assertRaisesRegex(ValueError, "changed on disk"):
                save_results(path, {**old, "three": self._record("three")}, expected=old)
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(read_results(path), newer)
            self.assertFalse(list(path.parent.glob("*.tmp")))

    def test_replacement_during_staging_is_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            save_results(path, {"one": self._record("one")})
            old = read_results(path)
            restored = Path(folder) / "restore.csv"
            save_results(restored, {"two": self._record("two")})
            replacement = restored.read_bytes()
            import os
            sync = os.fsync
            def external_restore(fd):
                sync(fd)
                os.replace(restored, path)
            with patch("tools.profile_counts_robot.os.fsync", side_effect=external_restore):
                with self.assertRaisesRegex(ValueError, "changed during staging"):
                    save_results(path, {**old, "three": self._record("three")}, expected=old)
            self.assertEqual(path.read_bytes(), replacement)
            self.assertFalse(list(path.parent.glob("*.tmp")))

    def test_bad_row_and_failed_replace_leave_previous_and_foreign_temp_unchanged(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            foreign = path.with_suffix(path.suffix + ".tmp")
            foreign.write_bytes(b"another writer")
            save_results(path, {"one": self._record("one")})
            before = path.read_bytes()
            for invalid in ({"one": self._record("two")},
                            {"one": {**self._record("one"), "unrecognized": "evidence"}}):
                with self.assertRaisesRegex(ValueError, "does not match"):
                    save_results(path, invalid)
                self.assertEqual(path.read_bytes(), before)
            with patch("tools.profile_counts_robot.os.replace", side_effect=OSError("fixture")):
                with self.assertRaises(OSError):
                    save_results(path, {"two": self._record("two")})
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(foreign.read_bytes(), b"another writer")
            # The persistent OS lock namespace is expected, not a leaked
            # staging file. Never delete a lockfile while another process
            # may hold it, and still reject every unexpected artifact.
            leases = path.parent / ".igc-profile-counts-leases"
            self.assertEqual(set(path.parent.iterdir()), {path, foreign, leases})
            entries = list(leases.iterdir())
            self.assertEqual(len(entries), 1)
            self.assertTrue(entries[0].is_file())
            self.assertRegex(entries[0].name, r"^\.instagram-action-counts-[0-9a-f]{64}\.lock$")

    @staticmethod
    def _windows_lock(code=5):
        error = PermissionError("simulated Windows sharing violation")
        error.winerror = code
        return error

    def test_windows_transient_replace_retries_same_staged_csv(self):
        import os
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            save_results(path, {"one": self._record("one")})
            old = read_results(path)
            updated = {**old, "two": self._record("two")}
            replace = os.replace
            attempts = []

            def transient(source, dest):
                attempts.append(source)
                if len(attempts) <= 2:
                    raise self._windows_lock(5 if len(attempts) == 1 else 32)
                replace(source, dest)

            with patch("tools.profile_counts_robot.os.replace", side_effect=transient), \
                    patch("tools.profile_counts_robot.time.sleep") as sleep:
                save_results(path, updated, expected=old)
            self.assertEqual(read_results(path), updated)
            self.assertEqual(len(attempts), 3)
            self.assertEqual(len(set(attempts)), 1)
            self.assertEqual(sleep.call_count, 2)
            self.assertFalse(list(path.parent.glob("*.tmp")))

    def test_windows_persistent_lock_stops_without_overwriting(self):
        from tools.profile_counts_robot import ResultsStorageError, _RESULT_REPLACE_BACKOFF
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            save_results(path, {"one": self._record("one")})
            old = read_results(path)
            before = path.read_bytes()
            with patch("tools.profile_counts_robot.os.replace", side_effect=self._windows_lock()) as replace, \
                    patch("tools.profile_counts_robot.time.sleep") as sleep:
                with self.assertRaisesRegex(ResultsStorageError, "local storage"):
                    save_results(path, {**old, "two": self._record("two")}, expected=old)
            self.assertEqual(replace.call_count, len(_RESULT_REPLACE_BACKOFF) + 1)
            self.assertEqual(sleep.call_count, len(_RESULT_REPLACE_BACKOFF))
            self.assertEqual(path.read_bytes(), before)
            self.assertFalse(list(path.parent.glob("*.tmp")))

    def test_windows_retry_cannot_overwrite_restore_during_backoff(self):
        import os
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            restore = Path(folder) / "restore.csv"
            save_results(path, {"one": self._record("one")})
            old = read_results(path)
            save_results(restore, {"three": self._record("three")})
            newer = restore.read_bytes()
            replace = os.replace
            with patch("tools.profile_counts_robot.os.replace", side_effect=self._windows_lock()) as blocked, \
                    patch("tools.profile_counts_robot.time.sleep", side_effect=lambda _: replace(restore, path)):
                with self.assertRaisesRegex(ValueError, "changed during staging"):
                    save_results(path, {**old, "two": self._record("two")}, expected=old)
            self.assertEqual(blocked.call_count, 1)
            self.assertEqual(path.read_bytes(), newer)
            self.assertFalse(list(path.parent.glob("*.tmp")))

    def test_corrupt_existing_index_cannot_be_replaced_by_seed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.csv"
            raw = b"username,username,followers,following,checked_at,status\none,two,1,2,2026-01-01,ok\n"
            path.write_bytes(raw)
            with self.assertRaisesRegex(ValueError, "duplicate"):
                save_results(path, {"one": self._record("one")})
            self.assertEqual(path.read_bytes(), raw)

    def test_queue_dedup_and_atomic_resume(self):
        with tempfile.TemporaryDirectory() as folder:
            base=Path(folder); src=base/"queue.csv"; dest=base/"result.csv"
            src.write_text("username,profile_url\none,https://www.instagram.com/one/\nONE,\n@two,\n",encoding="utf-8")
            self.assertEqual(read_queue(src), ["one","two"])
            record={"username":"one","followers":"23","following":"45",
                    "checked_at":"2026-10-11T00:00:00+00:00","source":"visible","status":"ok","approximate":"false"}
            save_results(dest,{"one":record})
            self.assertEqual(read_results(dest)["one"]["followers"],"23")
            self.assertFalse((base/"result.csv.tmp").exists())

if __name__ == "__main__":
    unittest.main()
