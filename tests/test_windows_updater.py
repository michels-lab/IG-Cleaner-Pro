"""Offline security and lifecycle tests for the installable Windows update manager."""
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import sys
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import windows_updater as wu
from profile_counts_bridge import Collector, build_server


class BytesResponse(io.BytesIO):
    def __init__(self, body, url):
        super().__init__(body)
        self.url = url

    def geturl(self):
        return self.url


def published(version="120.48", raw=None, stable=True, repository=wu.REPO):
    filename = "IG-Cleaner-Pro-Windows-Setup-v" + version + ".exe"
    tag = "v" + version
    base = "https://github.com/" + repository + "/releases/download/" + tag + "/"
    return {
        "tag_name":tag, "draft":False, "prerelease":not stable,
        "assets":[
            dict(name=filename, size=1_000_100 if raw is None else len(raw),
                 browser_download_url=base+filename),
            dict(name="SHA256SUMS.txt", browser_download_url=base+"SHA256SUMS.txt",
                 size=130)
        ],
        "body":"New test fixture release"
    }


class WindowsUpdaterTests(unittest.TestCase):
    def test_version_and_release_requirements(self):
        self.assertGreater(wu.numeric_version("v120.48"), wu.numeric_version("v120.47"))
        self.assertIsNone(wu.release_setup(published("120.46"), "120.47"))
        self.assertIsNone(wu.release_setup(published("120.47"), "120.47"))
        self.assertEqual(wu.release_setup(published(), "120.47")["version"], "120.48")
        with self.assertRaises(ValueError):
            wu.release_setup(published(stable=False), "120.47")
        with self.assertRaises(ValueError):
            wu.release_setup(published(repository="another-org/another-app"), "120.47")
        duplicate=published()
        duplicate["assets"].append(dict(duplicate["assets"][0]))
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            wu.release_setup(duplicate, "120.47")
        broken=published()
        broken["assets"]=broken["assets"][:1]
        with self.assertRaises(ValueError):
            wu.release_setup(broken, "120.47")
        with self.assertRaises(ValueError):
            wu.numeric_version("v120.48-beta")
        with self.assertRaises(ValueError):
            wu.numeric_version("vX.Y")

    def test_official_feed_digest_and_explicit_stable_flags(self):
        with TemporaryDirectory() as tmp:
            m=wu.WindowsUpdater("120.47",Path(tmp),Path(tmp)/"robots")
            release=published()
            release["assets"][0]["digest"]="sha256:"+"4"*64
            def fetch(url,*args,**kwargs):
                return json.dumps(release) if url==wu.RELEASE_API else "5"*64+"  "+release["assets"][0]["name"]+"\n"
            with patch.object(wu,"_fetch_text",side_effect=fetch):
                m._check()
            self.assertEqual(m.snapshot()["status"],"unavailable")
            self.assertIsNone(m.candidate)
            release["assets"][0]["digest"]="sha256:"+"5"*64
            with patch.object(wu,"_fetch_text",side_effect=fetch):
                m._check()
            self.assertEqual(m.snapshot()["status"],"update_available")
            for malformed in (None, 0, "false"):
                broken=published()
                broken["draft"]=malformed
                with self.assertRaises(ValueError):
                    wu.release_setup(broken,"120.47")
            broken=published()
            broken["assets"][0]["digest"]="md5:bad"
            with self.assertRaises(ValueError):
                wu.release_setup(broken,"120.47")

    def test_sha256_sums_require_unique_exact_filename(self):
        file="IG-Cleaner-Pro-Windows-Setup-v120.48.exe"
        h="a"*64
        self.assertEqual(wu.parse_sums(h+"  "+file+"\n",file),h)
        with self.assertRaisesRegex(ValueError,"missing"):
            wu.parse_sums(h+"  another.exe\n",file)
        with self.assertRaisesRegex(ValueError,"ambiguous"):
            wu.parse_sums(h+"  "+file+"\n"+h+"  "+file+"\n",file)

    def test_feed_state_requires_both_release_and_valid_checksum(self):
        with TemporaryDirectory() as tmp:
            m=wu.WindowsUpdater("120.47",Path(tmp),Path(tmp)/"robots")
            release=published()
            sha="4"*64
            def fetch(url,*_args,**_kwargs):
                return json.dumps(release) if url==wu.RELEASE_API else sha+"  "+release["assets"][0]["name"]+"\n"
            with patch.object(wu,"_fetch_text",side_effect=fetch):
                m.check()
                m.worker.join(timeout=4)
            self.assertFalse(m.worker.is_alive())
            self.assertEqual(m.snapshot()["status"],"update_available")
            self.assertEqual(m.snapshot()["latest"],"v120.48")
            self.assertNotIn("downloaded",m.snapshot())
            self.assertIsNone(m.downloaded)
            self.assertEqual(m.expected_sha,sha)
            with patch.object(wu,"_fetch_text",side_effect=ValueError("offline")):
                m.check()
                m.worker.join(timeout=4)
            self.assertEqual(m.snapshot()["status"],"unavailable")
            self.assertIsNone(m.downloaded)
            self.assertIsNone(m.candidate)
            self.assertIsNone(m.expected_sha)
            self.assertIsNone(m.snapshot()["latest"])
            self.assertIsNone(m.snapshot()["release_url"])
            self.assertEqual(m.snapshot()["notes"],"")

    def _available(self, root, contents):
        m=wu.WindowsUpdater("120.47",root,root/"robots")
        release=published(raw=contents)
        info=wu.release_setup(release,"120.47")
        m.candidate=info
        m.expected_sha=hashlib.sha256(contents).hexdigest()
        m.state["status"]="update_available"
        return m

    def test_download_checksum_atomic_and_manual_gate(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            content=b"Setup-fixture" + b"x"*(1_000_100-len(b"Setup-fixture"))
            m=self._available(root,content)
            with patch.object(wu,"urlopen",return_value=BytesResponse(content,m.candidate["download_url"])):
                m.download()
                m.worker.join(timeout=4)
            self.assertEqual(m.snapshot()["status"],"ready_to_install")
            self.assertTrue(m.downloaded.is_file())
            self.assertEqual(wu._sha256(m.downloaded),m.expected_sha)
            self.assertFalse(m.downloaded.with_suffix(".exe.partial").exists())
            self.assertEqual(m.snapshot()["progress"],100)
            with self.assertRaisesRegex(ValueError,"Check"):
                m.download()

    def test_download_rejects_changed_content_and_cleans_partial(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            original=b"A"*1_000_100
            m=self._available(root,original)
            with patch.object(wu,"urlopen",return_value=BytesResponse(b"B"*len(original),m.candidate["download_url"])):
                m.download()
                m.worker.join(timeout=4)
            self.assertEqual(m.snapshot()["status"],"error")
            self.assertIsNone(m.downloaded)
            self.assertFalse(list((root/"updates").glob("*.partial")))
            self.assertFalse(list((root/"updates").rglob("*.exe")))
            # A third-party redirected body must also fail closed.
            m.state["status"]="update_available"
            with patch.object(wu,"urlopen",return_value=BytesResponse(original,"https://outside.invalid/setup.exe")):
                m.download()
                m.worker.join(timeout=4)
            self.assertEqual(m.snapshot()["status"],"error")

    def test_cancelled_download_never_runs_installer(self):
        with TemporaryDirectory() as tmp:
            content=b"Z"*1_000_100
            m=self._available(Path(tmp),content)
            class CancelOnRead(BytesResponse):
                def read(self,size=-1):
                    m.cancel_download()
                    return super().read(size)
            with patch.object(wu,"urlopen",return_value=CancelOnRead(content,m.candidate["download_url"])):
                m.download()
                m.worker.join(timeout=4)
            self.assertEqual(m.snapshot()["status"],"postponed")
            self.assertIsNone(m.downloaded)
            self.assertFalse(list((Path(tmp)/"updates").glob("*.partial")))

    def test_eof_cancellation_never_promotes_complete_bytes(self):
        with TemporaryDirectory() as tmp:
            content=b"Z"*1_000_100
            m=self._available(Path(tmp),content)
            class CancelAtEOF(BytesResponse):
                def read(self,size=-1):
                    data=super().read(size)
                    if not data:
                        m.cancel_download()
                    return data
            with patch.object(wu,"urlopen",return_value=CancelAtEOF(content,m.candidate["download_url"])):
                m.download()
                m.worker.join(timeout=4)
            self.assertEqual(m.snapshot()["status"],"postponed")
            self.assertIsNone(m.downloaded)
            self.assertFalse(list((Path(tmp)/"updates").rglob("*.exe")))
            self.assertFalse(list((Path(tmp)/"updates").rglob("*.partial")))

    def test_two_update_managers_do_not_share_partial_or_changed_feed_destination(self):
        import threading
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            first=self._available(root,b"A"*1_000_100)
            second=self._available(root,b"B"*1_000_100)
            rendezvous=threading.Barrier(2)
            class ConcurrentResponse(BytesResponse):
                def __init__(self, body, url):
                    super().__init__(body,url)
                    self.first=True
                def read(self,size=-1):
                    if self.first:
                        self.first=False
                        rendezvous.wait(timeout=5)
                        self_test.assertEqual(len(list((root/"updates").glob("*.partial"))),2)
                        # Both workers must observe both files before either may finish.
                        rendezvous.wait(timeout=5)
                    return super().read(size)
            self_test=self
            first_response=ConcurrentResponse(b"A"*1_000_100,first.candidate["download_url"])
            second_response=ConcurrentResponse(b"B"*1_000_100,second.candidate["download_url"])
            # Deterministically assign each response by the calling worker.
            with patch.object(wu,"urlopen",side_effect=lambda *_a,**_kw:
                    first_response if threading.current_thread() is first.worker else second_response):
                first.download()
                second.download()
                first.worker.join(timeout=10)
                second.worker.join(timeout=10)
            self.assertEqual(first.snapshot()["status"],"ready_to_install")
            self.assertEqual(second.snapshot()["status"],"ready_to_install")
            self.assertNotEqual(first.downloaded,second.downloaded)
            self.assertEqual(wu._sha256(first.downloaded),first.expected_sha)
            self.assertEqual(wu._sha256(second.downloaded),second.expected_sha)
            self.assertFalse(list((root/"updates").rglob("*.partial")))

    def test_disk_denial_is_recoverable_and_does_not_stick_downloading(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"updates").write_text("not a directory")
            m=self._available(root,b"A"*1_000_100)
            with patch.object(wu,"urlopen") as network:
                m.download()
                m.worker.join(timeout=4)
            network.assert_not_called()
            self.assertEqual(m.snapshot()["status"],"error")
            self.assertIsNone(m.downloaded)

    def test_restore_point_keeps_robot_evidence_not_browser_cookies(self):
        with TemporaryDirectory() as tmp:
            home=Path(tmp)/"app"
            robots=Path(tmp)/"private-robot"
            (home/"workspace-browser").mkdir(parents=True)
            (home/"workspace-browser"/"Cookies").write_text("PRIVATE")
            (home/"IG-Cleaner-Pro.html").write_text("safe-app-file")
            (home/"second-window").mkdir()
            (home/"second-window"/"IG-Cleaner-Pro.html").write_text("second-ui")
            (home/"workspace-browser-secondary").mkdir()
            (home/"workspace-browser-secondary"/"Cookies").write_text("SECOND PRIVATE")
            robots.mkdir()
            (robots/"latest.csv").write_text("username,followers\nuser,50")
            (robots/"cycle.reaudit.json").write_text('{"targets":["user"]}')
            (robots/"cycle.done").write_text("user\n")
            (robots/"private.zip").write_text("PRIVATE")
            backup=wu.create_restore_point(home/"backups",home,robots,"120.47")
            with zipfile.ZipFile(backup) as z:
                names=z.namelist()
                self.assertIn("app/IG-Cleaner-Pro.html",names)
                self.assertEqual(z.read("app/second-window/IG-Cleaner-Pro.html"),b"second-ui")
                self.assertNotIn(b"SECOND PRIVATE",b"".join(z.read(n) for n in names))
                self.assertIn("robot/latest.csv",names)
                self.assertIn("robot/cycle.reaudit.json",names)
                self.assertIn("robot/cycle.done",names)
                self.assertNotIn("Cookies",str(names))
                self.assertNotIn("private.zip",str(names))
                self.assertIn(b"120.47",z.read("BACKUP-INFO.json"))

    def test_restore_point_integrity_manifest_detects_valid_zip_content_change(self):
        with TemporaryDirectory() as tmp:
            home=Path(tmp)/"app"
            robots=Path(tmp)/"robot"
            home.mkdir()
            robots.mkdir()
            (home/"IG-Cleaner-Pro.html").write_text("installed UI",encoding="utf-8")
            (robots/"history.json").write_text('{"result": "preserved"}',encoding="utf-8")
            backup=wu.create_restore_point(home/"backups",home,robots,"120.53")
            self.assertIsNone(wu.verify_restore_point(backup))
            with zipfile.ZipFile(backup) as z:
                manifest=json.loads(z.read("BACKUP-CHECKSUMS.json"))
                self.assertEqual(manifest["schema"],1)
                self.assertEqual(manifest["files"]["robot/history.json"],
                                 hashlib.sha256(b'{"result": "preserved"}').hexdigest())
                content={name:z.read(name) for name in z.namelist()}
            # Repack a valid ZIP with recomputed CRC but the original manifest:
            # CRC-only checks would accept it, SHA-256 must reject it.
            content["robot/history.json"]=b'{"result": "changed"}'
            with zipfile.ZipFile(backup,"w",compression=zipfile.ZIP_DEFLATED) as z:
                for name,body in content.items():
                    z.writestr(name,body)
            with self.assertRaisesRegex(ValueError,"integrity"):
                wu.verify_restore_point(backup)

    def test_restore_point_rejects_self_consistent_but_incomplete_archive(self):
        # ZIP CRC and a manifest derived from the ZIP itself both accept an
        # incomplete copy. Compare against the admitted source bytes instead.
        for altered in ("app/IG-Cleaner-Pro.html", "robot/history.json"):
            with self.subTest(altered=altered), TemporaryDirectory() as tmp:
                root = Path(tmp)
                home, robots, dest = root / "app", root / "robot", root / "backups"
                home.mkdir()
                robots.mkdir()
                (home / "IG-Cleaner-Pro.html").write_bytes(b"installed UI")
                (robots / "history.json").write_bytes(b'{"decision":"preserved"}')
                prior = wu.create_restore_point(dest, home, robots, "120.83")
                before = prior.read_bytes()
                original_write = zipfile.ZipFile.write
                def incomplete(archive, filename, arcname=None, *args, **kwargs):
                    if arcname == altered:
                        archive.writestr(arcname, b"truncated")
                    else:
                        original_write(archive, filename, arcname, *args, **kwargs)
                with patch.object(zipfile.ZipFile, "write", incomplete):
                    with self.assertRaisesRegex(ValueError, "integrity"):
                        wu.create_restore_point(dest, home, robots, "120.83")
                self.assertEqual(list(dest.iterdir()), [prior])
                self.assertEqual(prior.read_bytes(), before)
                self.assertEqual((home / "IG-Cleaner-Pro.html").read_bytes(), b"installed UI")
                self.assertEqual((robots / "history.json").read_bytes(), b'{"decision":"preserved"}')
                wu.verify_restore_point(wu.create_restore_point(dest, home, robots, "120.83"))

    def test_setup_refuses_archive_substituted_during_flush(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            robots = root / "robot"
            robots.mkdir()
            evidence = robots / "history.json"
            evidence.write_bytes(b'{"reviewed":"preserved"}')
            installer = root / "Setup.exe"
            installer.write_bytes(b"verified setup")
            prior = wu.create_restore_point(root / "backups", root, robots, "120.84")
            prior_bytes = prior.read_bytes()
            manager = wu.WindowsUpdater("120.84", root, robots)
            manager.downloaded = installer
            manager.expected_sha = hashlib.sha256(installer.read_bytes()).hexdigest()
            manager.state["status"] = "ready_to_install"
            real_fsync = wu.os.fsync
            def substitute(fd):
                real_fsync(fd)
                stage = next((root / "backups").glob("*.partial"))
                with zipfile.ZipFile(stage) as z:
                    info = z.read("BACKUP-INFO.json")
                replacement = b'{"reviewed":"different"}'
                with zipfile.ZipFile(stage, "w") as z:
                    z.writestr("BACKUP-INFO.json", info)
                    z.writestr("robot/history.json", replacement)
                    z.writestr("BACKUP-CHECKSUMS.json", json.dumps({
                        "schema": 1, "files": {"robot/history.json": hashlib.sha256(replacement).hexdigest()}}))
            with (patch.object(wu, "running_on_windows", return_value=True),
                  patch.object(wu.os, "fsync", side_effect=substitute),
                  patch.object(wu.subprocess, "Popen") as launch):
                with self.assertRaisesRegex(ValueError, "integrity|source"):
                    manager.install()
                launch.assert_not_called()
            self.assertEqual(manager.snapshot()["status"], "ready_to_install")
            self.assertEqual(list((root / "backups").iterdir()), [prior])
            self.assertEqual(prior.read_bytes(), prior_bytes)
            self.assertEqual(evidence.read_bytes(), b'{"reviewed":"preserved"}')
            wu.verify_restore_point(wu.create_restore_point(root / "backups", root, robots, "120.84"))

    def test_setup_preserves_originals_on_late_archive_substitution_or_name_collision(self):
        for change in ("replacement", "collision"):
            with self.subTest(change=change), TemporaryDirectory() as tmp:
                root = Path(tmp)
                robots = root / "robot"
                robots.mkdir()
                source = robots / "history.json"
                source.write_bytes(b"original decisions")
                installer = root / "Setup.exe"
                installer.write_bytes(b"verified setup")
                prior = wu.create_restore_point(root / "backups", root, robots, "120.84")
                prior_bytes = prior.read_bytes()
                manager = wu.WindowsUpdater("120.84", root, robots)
                manager.downloaded = installer
                manager.expected_sha = hashlib.sha256(installer.read_bytes()).hexdigest()
                manager.state["status"] = "ready_to_install"
                original_create = wu._create_restore_point
                real_publish = wu._publish_new_file
                def replace_after_creation(*args):
                    receipt = original_create(*args)
                    with zipfile.ZipFile(receipt.path, "w") as z:
                        z.writestr("BACKUP-INFO.json", '{"schema":2}')
                        z.writestr("BACKUP-CHECKSUMS.json", '{"schema":1,"files":{}}')
                    return receipt
                def collide(staged, target):
                    target.write_bytes(b"preexisting backup evidence")
                    return real_publish(staged, target)
                with (patch.object(wu, "running_on_windows", return_value=True),
                      patch.object(wu, "_create_restore_point", side_effect=replace_after_creation if change=="replacement" else original_create),
                      patch.object(wu, "_publish_new_file", side_effect=collide if change=="collision" else real_publish),
                      patch.object(wu.subprocess, "Popen") as launch):
                    with self.assertRaises((ValueError, FileExistsError)):
                        manager.install()
                    launch.assert_not_called()
                self.assertEqual(manager.snapshot()["status"], "ready_to_install")
                self.assertEqual(prior.read_bytes(), prior_bytes)
                self.assertEqual(source.read_bytes(), b"original decisions")
                self.assertFalse(list((root / "backups").glob("*.partial")))
                if change == "collision":
                    self.assertIn(b"preexisting backup evidence", [p.read_bytes() for p in (root / "backups").glob("*.zip")])

    def test_restore_point_manifest_cannot_authorize_private_or_unrecognized_paths(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "private.zip"
            for name in ("app/workspace-browser/Cookies", "app/raw-export.json",
                         "app/recovery/primary/" + "a"*64 + "/cookies.json",
                         "app/recovery/third/" + "a"*64 + "/restore-intent.json",
                         "robot/export.zip"):
                with self.subTest(name=name):
                    data = b"synthetic private evidence"
                    with zipfile.ZipFile(archive, "w") as z:
                        z.writestr("BACKUP-INFO.json", '{"schema":2}')
                        z.writestr(name, data)
                        z.writestr("BACKUP-CHECKSUMS.json", json.dumps({
                            "schema": 1, "files": {name: hashlib.sha256(data).hexdigest()}}))
                    with self.assertRaisesRegex(ValueError, "outside|unsafe"):
                        wu.verify_restore_point(archive)

    def test_restore_point_missing_manifest_duplicate_and_unsafe_name_fail_closed(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            broken=root/"bad.zip"
            with zipfile.ZipFile(broken,"w") as z:
                z.writestr("BACKUP-INFO.json",'{"schema":2}')
            with self.assertRaises(ValueError):
                wu.verify_restore_point(broken)
            with zipfile.ZipFile(broken,"w") as z:
                z.writestr("BACKUP-INFO.json",'{"schema":2}')
                z.writestr("BACKUP-CHECKSUMS.json",json.dumps({
                    "schema":1,"files":{"robot/../escaped.json":hashlib.sha256(b"bad").hexdigest()}}))
                z.writestr("robot/../escaped.json",b"bad")
            with self.assertRaisesRegex(ValueError,"unsafe"):
                wu.verify_restore_point(broken)
            with zipfile.ZipFile(broken,"a") as z:
                z.writestr("robot/../escaped.json",b"duplicate")
            with self.assertRaisesRegex(ValueError,"duplicate"):
                wu.verify_restore_point(broken)

    def test_restore_point_blocks_symlink_data_and_preserves_existing_files(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            home=root/"app"
            robots=root/"robots"
            secret=root/"private.json"
            secret.write_text("COOKIE-LIKE PRIVATE CONTENT",encoding="utf-8")
            home.mkdir()
            robots.mkdir()
            (robots/"safe.json").write_text('{"audit": 1}',encoding="utf-8")
            try:
                (robots/"linked.json").symlink_to(secret)
            except (OSError, NotImplementedError):
                pass
            backup=wu.create_restore_point(home/"backups",home,robots,"120.53")
            with zipfile.ZipFile(backup) as z:
                self.assertIn("robot/safe.json",z.namelist())
                self.assertNotIn("robot/linked.json",z.namelist())
                self.assertNotIn(b"COOKIE-LIKE PRIVATE CONTENT",b"".join(z.read(n) for n in z.namelist()))

    def test_restore_point_rejects_hardlinked_private_evidence_before_setup(self):
        for relative in ("app/IG-Cleaner-Pro.html",
                         "app/second-window/IG-Cleaner-Pro.html",
                         "robots/history.json", "robots/history.csv",
                         "robots/history.done"):
            with self.subTest(relative=relative), TemporaryDirectory() as tmp:
                root = Path(tmp)
                home, robots = root/"app", root/"robots"
                home.mkdir(); robots.mkdir()
                original = root/"outside-private"
                original.write_bytes(b"synthetic private bytes")
                alias = root/relative
                alias.parent.mkdir(parents=True, exist_ok=True)
                alias.hardlink_to(original)
                installer = root/"Setup.exe"
                installer.write_bytes(b"verified")
                m = wu.WindowsUpdater("120.53", home, robots)
                m.downloaded = installer
                m.expected_sha = hashlib.sha256(b"verified").hexdigest()
                m.state["status"] = "ready_to_install"
                with (patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(wu.subprocess,"Popen") as launch):
                    with self.assertRaisesRegex(ValueError,"hard links"):
                        m.install()
                    launch.assert_not_called()
                self.assertEqual(m.snapshot()["status"], "ready_to_install")
                self.assertEqual(original.read_bytes(), b"synthetic private bytes")
                self.assertEqual(alias.read_bytes(), original.read_bytes())
                self.assertFalse(list((home/"backups").glob("*.zip")))
                self.assertEqual(installer.read_bytes(), b"verified")

    def test_restore_point_rechecks_link_count_after_read(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp); robots = root/"robots"; robots.mkdir()
            evidence = robots/"history.json"
            evidence.write_bytes(b"synthetic evidence")
            original_write = zipfile.ZipFile.write
            def write(archive, path, *args, **kwargs):
                result = original_write(archive, path, *args, **kwargs)
                if Path(path) == evidence:
                    (root/"late-alias").hardlink_to(evidence)
                return result
            with patch.object(zipfile.ZipFile,"write",write):
                with self.assertRaisesRegex(ValueError,"hard links"):
                    wu.create_restore_point(root/"backups",root,robots,"120.53")
            self.assertFalse(list((root/"backups").iterdir()))
            self.assertEqual(evidence.read_bytes(), b"synthetic evidence")
            self.assertEqual((root/"late-alias").read_bytes(), evidence.read_bytes())

    def test_restore_rejects_windows_aliases_and_duplicate_manifest_keys(self):
        with TemporaryDirectory() as tmp:
            backup=Path(tmp)/"bad.zip"
            digest=hashlib.sha256(b"x").hexdigest()
            for names in (["robot/History.json","robot/history.JSON"],
                          ["robot/history.json:stream"],
                          ["robot/NUL.json"],["robot/name. /history.json"],
                          ["robot/a.json","robot/a.json/nested.json"]):
                with self.subTest(names=names):
                    with zipfile.ZipFile(backup,"w") as z:
                        z.writestr("BACKUP-INFO.json",'{"schema":2}')
                        z.writestr("BACKUP-CHECKSUMS.json",json.dumps({"schema":1,"files":dict.fromkeys(names,digest)}))
                        for name in names:
                            z.writestr(name,b"x")
                    with self.assertRaises(ValueError):
                        wu.verify_restore_point(backup)
            with zipfile.ZipFile(backup,"w") as z:
                z.writestr("BACKUP-INFO.json",'{"schema":2,"schema":2}')
                z.writestr("BACKUP-CHECKSUMS.json",'{"schema":1,"files":{}}')
            with self.assertRaisesRegex(ValueError,"Duplicate"):
                wu.verify_restore_point(backup)

    def test_restore_rejects_concurrent_change_and_new_evidence_without_spawning(self):
        for change in ("rewrite","new","removed"):
            with self.subTest(change=change), TemporaryDirectory() as tmp:
                root=Path(tmp); robots=root/"robots"; robots.mkdir()
                evidence=robots/"saved.json"; evidence.write_text('{"saved":true}')
                installer=root/"Setup.exe"; installer.write_bytes(b"verified")
                m=wu.WindowsUpdater("120.53",root,robots)
                m.downloaded=installer; m.expected_sha=hashlib.sha256(b"verified").hexdigest()
                m.state["status"]="ready_to_install"
                original=zipfile.ZipFile.write
                def write(z,path,*args,**kwargs):
                    result=original(z,path,*args,**kwargs)
                    if Path(path)==evidence:
                        if change=="rewrite": evidence.write_text('{"changed":true,"new":1}')
                        elif change=="new": (robots/"new.done").write_text("fixture\n")
                        else: evidence.unlink()
                    return result
                with (patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(zipfile.ZipFile,"write",write),
                      patch.object(wu.subprocess,"Popen") as launch):
                    with self.assertRaises((ValueError,OSError)):
                        m.install()
                    launch.assert_not_called()
                self.assertEqual(m.snapshot()["status"],"ready_to_install")
                self.assertEqual(list((root/"backups").iterdir()),[])
                self.assertEqual(installer.read_bytes(),b"verified")

    def test_restore_point_flush_failure_blocks_setup_and_preserves_sources(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); robots=root/"robots"; robots.mkdir()
            evidence=robots/"saved.json"; evidence.write_text('{"saved":true}')
            installer=root/"Setup.exe"; installer.write_bytes(b"verified")
            m=wu.WindowsUpdater("120.53",root,robots)
            m.downloaded=installer; m.expected_sha=hashlib.sha256(b"verified").hexdigest()
            m.state["status"]="ready_to_install"
            with (patch.object(wu,"running_on_windows",return_value=True),
                  patch.object(wu.os,"fsync",side_effect=OSError("fixture flush failure")),
                  patch.object(wu.subprocess,"Popen") as launch):
                with self.assertRaisesRegex(OSError,"flush failure"):
                    m.install()
                launch.assert_not_called()
            self.assertEqual(m.snapshot()["status"],"ready_to_install")
            self.assertEqual(evidence.read_text(),'{"saved":true}')
            self.assertEqual(list((root/"backups").iterdir()),[])

    def test_restore_prunes_reparse_subdirectories_before_descent(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); robots=root/"robots"; robots.mkdir()
            (robots/"safe.json").write_text("safe")
            private=robots/"linked-dir"; private.mkdir()
            (private/"private.json").write_text("PRIVATE")
            real=wu._is_linked
            ino=private.stat().st_ino
            def linked(info):
                return real(info) or info.st_ino==ino
            with patch.object(wu,"_is_linked",side_effect=linked):
                backup=wu.create_restore_point(root/"backups",root,robots,"120.53")
            with zipfile.ZipFile(backup) as z:
                self.assertIn("robot/safe.json",z.namelist())
                self.assertNotIn("robot/linked-dir/private.json",z.namelist())

    def test_installer_never_launches_if_finished_backup_integrity_check_fails(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"robots").mkdir()
            (root/"robots"/"saved.json").write_text('{"status":"saved"}')
            installer=root/"updates"/"Setup.exe"
            installer.parent.mkdir()
            installer.write_bytes(b"verified installer")
            m=wu.WindowsUpdater("120.53",root,root/"robots")
            m.downloaded=installer
            m.expected_sha=hashlib.sha256(b"verified installer").hexdigest()
            m.state["status"]="ready_to_install"
            with patch.object(wu,"running_on_windows",return_value=True):
                with patch.object(wu,"verify_restore_point",
                                  side_effect=[None,None,ValueError("backup integrity failure")]):
                    with patch.object(wu.subprocess,"Popen") as launch:
                        with self.assertRaisesRegex(ValueError,"integrity"):
                            m.install()
                        launch.assert_not_called()
            self.assertEqual(m.snapshot()["status"],"ready_to_install")
            self.assertTrue(list((root/"backups").glob("*.zip")))
            self.assertEqual((root/"robots"/"saved.json").read_text(),'{"status":"saved"}')

    def test_backup_rechecks_hash_and_blocks_concurrent_requests(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            installer=root/"Setup.exe"
            installer.write_bytes(b"verified")
            m=wu.WindowsUpdater("120.53",root,root/"robots")
            m.downloaded=installer
            m.expected_sha=hashlib.sha256(b"verified").hexdigest()
            m.state["status"]="ready_to_install"
            original_backup=wu._create_restore_point
            def backup(*args):
                self.assertEqual(m.snapshot()["status"],"preparing_install")
                with self.assertRaises(ValueError):
                    m.install()
                with self.assertRaises(ValueError):
                    m.check()
                installer.write_bytes(b"changed during backup")
                return original_backup(*args)
            with (patch.object(wu,"running_on_windows",return_value=True),
                  patch.object(wu,"_create_restore_point",side_effect=backup),
                  patch.object(wu.subprocess,"Popen") as launch):
                with self.assertRaisesRegex(ValueError,"changed"):
                    m.install()
            launch.assert_not_called()
            self.assertEqual(m.snapshot()["status"],"ready_to_install")
            self.assertTrue(list((root/"backups").glob("*.zip")))

    def test_setup_launcher_exit_reenables_check_without_claiming_install(self):
        from unittest.mock import Mock
        for exit_code in (0, 2):
            with self.subTest(exit_code=exit_code), TemporaryDirectory() as tmp:
                root=Path(tmp)
                installer=root/"Setup.exe"
                installer.write_bytes(b"verified")
                m=wu.WindowsUpdater("120.53",root,root/"robots")
                m.downloaded=installer
                m.expected_sha=hashlib.sha256(b"verified").hexdigest()
                m.state["status"]="ready_to_install"
                process=Mock()
                process.poll.return_value=None
                with (patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(wu.subprocess,"Popen",return_value=process)):
                    self.assertEqual(m.install()["status"],"installer_started")
                    with self.assertRaises(ValueError):
                        m.check()
                    process.poll.return_value=exit_code
                    state=m.snapshot()
                    self.assertEqual(state["status"],"installer_exited")
                    self.assertEqual(state["current"],"120.53")
                    self.assertIn("installation is not confirmed",state["message"])
                    self.assertIn("Local pre-update state backup",state["notes"])
                    with patch.object(wu,"_fetch_text",side_effect=OSError("offline")):
                        m.check()
                        m.worker.join(timeout=4)
                    self.assertEqual(m.snapshot()["status"],"unavailable")

    def test_install_slot_admission_lifetime_and_failure_release(self):
        import threading
        from unittest.mock import Mock
        for failure in ("occupied", "backup", "spawn", None):
            with self.subTest(failure=failure), TemporaryDirectory() as tmp:
                root=Path(tmp); installer=root/"Setup.exe"; installer.write_bytes(b"verified")
                released=threading.Event(); held=[]
                def release():
                    held.remove("slots"); released.set()
                def reserve():
                    if failure=="occupied":
                        raise ValueError("other window open")
                    held.append("slots")
                    return release
                manager=wu.WindowsUpdater("120.53",root,root/"robots",reserve_install_windows=reserve)
                manager.downloaded=installer; manager.expected_sha=hashlib.sha256(b"verified").hexdigest()
                manager.state["status"]="ready_to_install"
                exited=threading.Event()
                class Process:
                    def poll(self):
                        return 0 if exited.is_set() else None
                    def wait(self):
                        if not exited.wait(5):
                            raise OSError("fixture process still running")
                        return 0
                process=Process()
                original=wu._create_restore_point
                def backup(*args):
                    self.assertEqual(held,["slots"])
                    if failure=="backup":
                        raise OSError("fixture backup failed")
                    return original(*args)
                def spawn(*args,**kwargs):
                    self.assertEqual(held,["slots"])
                    if failure=="spawn":
                        raise OSError("fixture spawn failed")
                    return process
                with (patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(wu,"_create_restore_point",side_effect=backup) as backed,
                      patch.object(wu.subprocess,"Popen",side_effect=spawn) as launched):
                    if failure:
                        with self.assertRaises((OSError,ValueError)):
                            manager.install()
                        self.assertEqual(held,[])
                        self.assertEqual(released.is_set(),failure!="occupied")
                        if failure=="occupied":
                            backed.assert_not_called()
                        if failure!="spawn":
                            launched.assert_not_called()
                    else:
                        self.assertEqual(manager.install()["status"],"installer_started")
                        self.assertEqual(held,["slots"])
                        # No UI status poll is needed to release other slots.
                        exited.set()
                        self.assertTrue(released.wait(4))
                        self.assertEqual(held,[])
                        self.assertEqual(manager.snapshot()["status"],"installer_exited")
                        self.assertIsNone(manager.install_windows_release)

    def test_thread_creation_failure_does_not_leave_false_checking(self):
        with TemporaryDirectory() as tmp:
            m=wu.WindowsUpdater("120.53",Path(tmp),Path(tmp)/"robots")
            with patch.object(wu.threading,"Thread",side_effect=RuntimeError("thread denied")):
                with self.assertRaises(RuntimeError):
                    m.check()
            self.assertEqual(m.snapshot()["status"],"idle")
            self.assertIsNone(m.worker)

    def test_local_server_requires_session_token_and_explicit_install_phrase(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            m=wu.WindowsUpdater("120.47",root,root/"robots")
            server=build_server(Collector(root/"robots",root/"chrome"),"my-private-capability",0,updater=m)
            import http.client
            import threading
            t=threading.Thread(target=server.serve_forever,daemon=True)
            t.start()
            try:
                conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=5)
                conn.request("GET","/api/update/status")
                self.assertEqual(conn.getresponse().status,403)
                conn.close()
                conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=5)
                conn.request("GET","/api/update/status",headers={"X-IGC-Bridge-Token":"my-private-capability","Origin":"null"})
                response=conn.getresponse()
                self.assertEqual(response.status,200)
                self.assertEqual(json.loads(response.read())["current"],"120.47")
                conn.close()
                conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=5)
                body=json.dumps({"confirm":"no"})
                conn.request("POST","/api/update/install",body=body,headers={
                    "X-IGC-Bridge-Token":"my-private-capability","Origin":"null","Content-Type":"application/json"})
                response=conn.getresponse()
                self.assertGreaterEqual(response.status,400)
                conn.close()
            finally:
                server.shutdown()
                server.server_close()
                t.join(timeout=4)

    def test_recheck_checksum_before_installer_with_preserved_data(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            path=root/"updates"/"Setup.exe"
            path.parent.mkdir()
            path.write_bytes(b"original")
            m=wu.WindowsUpdater("120.47",root,root/"robots")
            m.downloaded=path
            m.expected_sha=hashlib.sha256(b"original").hexdigest()
            m.state["status"]="ready_to_install"
            path.write_bytes(b"tampered")
            with patch.object(wu,"running_on_windows",return_value=True):
                with patch.object(wu.subprocess,"Popen") as p:
                    with self.assertRaisesRegex(ValueError,"changed"):
                        m.install()
                    p.assert_not_called()
                    self.assertFalse((root/"backups").exists())
            path.write_bytes(b"original")
            (root/"robots").mkdir()
            (root/"robots"/"saved.csv").write_text("preserve")
            with patch.object(wu,"running_on_windows",return_value=True):
                with patch.object(wu.subprocess,"Popen") as p:
                    result=m.install()
            p.assert_called_once()
            self.assertEqual(result["status"],"installer_started")
            self.assertTrue(list((root/"backups").glob("*.zip")))
            self.assertEqual((root/"robots"/"saved.csv").read_text(),"preserve")


if __name__=="__main__":
    unittest.main()


class WorkspaceRecoveryTests(unittest.TestCase):
    OWNER = "u_fixture_17"
    ACCOUNT = "ig_fixture_a"
    PROTECTED = "ig_v13_protected"
    REVIEW = "ig_v15_review_meta"

    @staticmethod
    def _observed(store, operation, owner, account, *args, **kwargs):
        # Existing tests exercise normal, freshly observed UI requests.
        revision=store.preview(owner,account)["restore_revision"]
        return getattr(store,operation)(owner,account,*args,revision=revision,**kwargs)

    def values(self, n=1):
        return {self.PROTECTED: json.dumps(["fixture_" + str(i) for i in range(1,n+1)]),
                self.REVIEW: json.dumps({"fixture_" + str(i): {"reviewedAt": i} for i in range(1,n+1)})}

    def test_recovery_survives_cache_removal_and_isolates_account_and_slot(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = wu.WorkspaceRecovery(root, "primary")
            second = wu.WorkspaceRecovery(root, "secondary")
            receipt = first.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            cache = root / "chrome-cache"
            cache.mkdir()
            (cache / "synthetic").write_text("temporary")
            import shutil
            shutil.rmtree(cache)
            reopened = wu.WorkspaceRecovery(root, "primary")
            self.assertEqual(reopened.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], self.values())
            self.assertIsNone(second.preview(self.OWNER, self.ACCOUNT)["generation"])
            self.assertIsNone(reopened.preview(self.OWNER, "ig_fixture_b")["generation"])
            self.assertIsNone(reopened.preview("u_other_7", self.ACCOUNT)["generation"])
            self.assertTrue(reopened.capture(self.OWNER, self.ACCOUNT, self.values(), receipt["digest"])["unchanged"])

    def test_historical_inventory_and_export_are_verified_scoped_and_read_only(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root)
            ids=[]
            for n in range(1,4):
                ids.append(store.capture(self.OWNER,self.ACCOUNT,self.values(n),ids[-1] if ids else None)["digest"])
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            files=store._generations(scope)
            before={p.name:p.read_bytes() for p in files}
            entries=store.list_generations(self.OWNER,self.ACCOUNT)["entries"]
            self.assertEqual([e["digest"] for e in entries],ids[::-1])
            self.assertTrue(all(e["status"]=="verified" and "values" not in e for e in entries))
            older=store.export_generation(self.OWNER,self.ACCOUNT,ids[0])["generation"]
            self.assertEqual(older["values"],self.values(1))
            # The actual Desktop download helper prefixes UTF-8 BOM.
            other=wu.WorkspaceRecovery(root,"secondary")
            raw="\ufeff"+json.dumps(older)
            self.assertEqual(other.inspect_import(self.OWNER,self.ACCOUNT,raw)["generation"],older)
            with self.assertRaises(ValueError):
                other.inspect_import(self.OWNER,self.ACCOUNT,"\ufeff"+raw)
            with self.assertRaises(ValueError):
                store.inspect_import(self.OWNER,self.ACCOUNT,raw)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],ids[-1])
            self.assertEqual(before,{p.name:p.read_bytes() for p in files})
            for other,owner,account in ((store,self.OWNER,"ig_fixture_b"),
                                        (store,"u_other_7",self.ACCOUNT),
                                        (wu.WorkspaceRecovery(root,"secondary"),self.OWNER,self.ACCOUNT)):
                self.assertEqual(other.list_generations(owner,account)["entries"],[])
                with self.assertRaises(ValueError):
                    other.export_generation(owner,account,ids[0])
            for bad in ("../generation.json","a"*63,None):
                with self.assertRaises(ValueError):
                    store.export_generation(self.OWNER,self.ACCOUNT,bad)
            # A historical export must not silently fall back when the
            # selected file is corrupt, rotated away or in another scope.
            files[0].write_text("{}")
            entries=store.list_generations(self.OWNER,self.ACCOUNT)["entries"]
            self.assertEqual(entries[0]["status"],"unreadable")
            self.assertIsNone(entries[0]["digest"])
            with self.assertRaises(ValueError):
                store.export_generation(self.OWNER,self.ACCOUNT,ids[-1])
            self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,ids[1])["generation"]["values"],self.values(2))
            self.assertEqual(files[0].read_text(),"{}")
            # The UI is read-only even with a pending restore.
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,ids[1])
            self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,ids[0])["generation"]["digest"],ids[0])
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],ids[1])
            with self.assertRaises(ValueError):
                self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,ids[0])

    def test_empty_partial_stale_and_credentials_cannot_replace_good_generation(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            receipt = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            for values, expected in [
                ({self.PROTECTED: "[]"}, receipt["digest"]),
                ({self.PROTECTED: '["other"]'}, receipt["digest"]),
                (self.values(2), None),
                ({**self.values(), "igc_v12027_supabase_session": "{}"}, receipt["digest"]),
                ({**self.values(), self.REVIEW: '{"x":{"access_token":"secret"}}'}, receipt["digest"]),
                ({**self.values(), self.REVIEW: '{"x":1,"x":2}'}, receipt["digest"]),
            ]:
                with self.subTest(values=list(values)), self.assertRaises(ValueError):
                    store.capture(self.OWNER, self.ACCOUNT, values, expected)
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["digest"], receipt["digest"])
            with self.assertRaises(ValueError):
                store.preview(self.OWNER, "legacy")

    def test_disk_failure_and_corrupt_newest_leave_prior_generation_readable(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            first = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            with patch.object(wu, "_publish_new_file", side_effect=OSError("fixture disk failure")):
                with self.assertRaises(OSError):
                    store.capture(self.OWNER, self.ACCOUNT, self.values(2), first["digest"])
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["digest"], first["digest"])
            second = store.capture(self.OWNER, self.ACCOUNT, self.values(2), first["digest"])
            paths = store._generations(wu._recovery_scope(self.OWNER, self.ACCOUNT))
            paths[0].write_text('{"truncated":true}')
            result = store.preview(self.OWNER, self.ACCOUNT)
            self.assertEqual(result["corrupt_newer"], 1)
            self.assertEqual(result["generation"]["digest"], first["digest"])
            with self.assertRaises(ValueError):
                store.capture(self.OWNER, self.ACCOUNT, self.values(3), second["digest"])
            self.assertTrue(paths[0].exists())

    def test_corrupt_staged_generation_and_intent_never_replace_verified_state(self):
        # A successful flush can still leave invalid bytes. Previously they
        # were promoted before the first canonical readback.
        for operation in ("capture", "begin", "abandon"):
            with self.subTest(operation=operation), TemporaryDirectory() as tmp:
                root = Path(tmp)
                store = wu.WorkspaceRecovery(root)
                other = wu.WorkspaceRecovery(root, "secondary")
                receipt = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
                other.capture(self.OWNER, self.ACCOUNT, self.values(2), None)
                digest = receipt["digest"]
                if operation == "abandon":
                    self._observed(store, "begin_restore", self.OWNER, self.ACCOUNT, digest)
                scope = wu._recovery_scope(self.OWNER, self.ACCOUNT)
                before = store.preview(self.OWNER, self.ACCOUNT)
                def inventory():
                    return {str(p.relative_to(root)): p.read_bytes()
                            for p in root.rglob("*.json")}
                original = inventory()
                real_fsync = wu.os.fsync
                def corrupt_stage(fd):
                    wu.os.lseek(fd, 0, wu.os.SEEK_SET)
                    wu.os.write(fd, b"{}")
                    wu.os.ftruncate(fd, 2)
                    real_fsync(fd)
                def mutate():
                    if operation == "capture":
                        return store.capture(self.OWNER, self.ACCOUNT, self.values(2), digest)
                    if operation == "begin":
                        return self._observed(store, "begin_restore", self.OWNER, self.ACCOUNT, digest)
                    return self._observed(store, "abandon_restore", self.OWNER, self.ACCOUNT, digest,
                                          "abandon_restore_intent")
                with patch.object(wu.os, "fsync", side_effect=corrupt_stage):
                    with self.assertRaises(ValueError):
                        mutate()
                self.assertEqual(inventory(), original)
                self.assertEqual(store.preview(self.OWNER, self.ACCOUNT), before)
                self.assertEqual(list(root.rglob("*.partial")), [])
                self.assertEqual(len(store._generations(scope)), 1)
                result = mutate()
                if operation == "capture":
                    self.assertNotEqual(result["digest"], digest)
                    self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], self.values(2))
                else:
                    self.assertEqual(result["pending"], operation == "begin")
                self.assertEqual(other.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], self.values(2))

    def test_staged_capture_and_restore_reject_concurrent_scope_changes(self):
        for operation, competing_operation in (("capture", "capture"),
                                               ("capture", "begin_restore"),
                                               ("begin_restore", "capture")):
            with self.subTest(operation=operation, competing=competing_operation), TemporaryDirectory() as tmp:
                root = Path(tmp)
                store = wu.WorkspaceRecovery(root)
                competing = wu.WorkspaceRecovery(root)
                other = wu.WorkspaceRecovery(root, "secondary")
                first = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
                other.capture(self.OWNER, self.ACCOUNT, self.values(2), None)
                digest = first["digest"]
                observed = store.preview(self.OWNER, self.ACCOUNT)
                fsync = wu.os.fsync
                competitor = []
                def change_scope(fd):
                    fsync(fd)
                    with patch.object(wu.os, "fsync", side_effect=fsync):
                        if competing_operation == "capture":
                            competing.capture(self.OWNER, self.ACCOUNT, self.values(3), digest)
                        else:
                            self._observed(competing, "begin_restore", self.OWNER, self.ACCOUNT, digest)
                    competitor.append({str(p.relative_to(root)):p.read_bytes()
                                       for p in root.rglob("*.json")})
                with patch.object(wu.os, "fsync", side_effect=change_scope):
                    with self.assertRaisesRegex(ValueError, "changed"):
                        if operation == "capture":
                            store.capture_observed(self.OWNER, self.ACCOUNT, self.values(2), digest,
                                                   revision=observed["restore_revision"])
                        else:
                            store.begin_restore(self.OWNER, self.ACCOUNT, digest,
                                                revision=observed["restore_revision"])
                self.assertEqual(len(competitor), 1)
                self.assertEqual({str(p.relative_to(root)):p.read_bytes()
                                  for p in root.rglob("*.json")}, competitor[0])
                self.assertEqual(list(root.rglob("*.partial")), [])
                current = store.preview(self.OWNER, self.ACCOUNT)
                if competing_operation == "capture":
                    self.assertEqual(current["generation"]["values"], self.values(3))
                    self.assertIsNone(current["restore_pending"])
                    store.capture(self.OWNER, self.ACCOUNT, self.values(4), current["generation"]["digest"])
                else:
                    self.assertEqual(current["restore_pending"], digest)
                    self._observed(store, "abandon_restore", self.OWNER, self.ACCOUNT, digest,
                                   "abandon_restore_intent")
                    store.capture(self.OWNER, self.ACCOUNT, self.values(2), digest)
                self.assertEqual(other.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], self.values(2))

    def test_retention_does_not_prune_after_new_restore_revision(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = wu.WorkspaceRecovery(root)
            other = wu.WorkspaceRecovery(root, "secondary")
            expected = None
            for n in range(1, wu.RECOVERY_RETAIN + 1):
                expected = store.capture(self.OWNER, self.ACCOUNT, self.values(n), expected)["digest"]
            other.capture(self.OWNER, self.ACCOUNT, self.values(2), None)
            originals = {p:p.read_bytes() for p in root.rglob("*.json")}
            original_read = wu._read_recovery
            started = []
            # An independently observed restore begins just after publication,
            # before the stale capture starts pruning its prior inventory.
            def concurrent(path, *args, **kwargs):
                doc = original_read(path, *args, **kwargs)
                if (not started and not path.name.startswith(".")
                        and doc["values"] == self.values(wu.RECOVERY_RETAIN + 1)):
                    started.append(True)
                    competitor = wu.WorkspaceRecovery(root)
                    self._observed(competitor, "begin_restore", self.OWNER, self.ACCOUNT, doc["digest"])
                return doc
            with patch.object(wu, "_read_recovery", side_effect=concurrent):
                with self.assertRaisesRegex(ValueError, "changed"):
                    store.capture(self.OWNER, self.ACCOUNT, self.values(wu.RECOVERY_RETAIN + 1), expected)
            self.assertTrue(started)
            self.assertTrue(all(p.read_bytes() == data for p, data in originals.items()))
            view = store.preview(self.OWNER, self.ACCOUNT)
            self.assertEqual(view["restore_pending"], view["generation"]["digest"])
            self._observed(store, "abandon_restore", self.OWNER, self.ACCOUNT,
                           view["restore_pending"], "abandon_restore_intent")
            receipt = store.capture(self.OWNER, self.ACCOUNT,
                                    self.values(wu.RECOVERY_RETAIN + 2), view["generation"]["digest"])
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["digest"], receipt["digest"])
            self.assertEqual(other.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], self.values(2))

    def test_update_uses_same_bounded_generation_inventory_as_recovery(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = wu.WorkspaceRecovery(root)
            scope = wu._recovery_scope(self.OWNER, self.ACCOUNT)
            store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            directory = store._directory(scope)
            # All documents are independently valid. A corrupt fixture would
            # fail the old updater for the wrong reason.
            for n in range(wu.RECOVERY_SCAN_LIMIT):
                doc = {"schema": 1, "scope": scope, "created": f"{n:020d}", "values": self.values()}
                doc["digest"] = hashlib.sha256(wu._recovery_bytes(doc)).hexdigest()
                (directory / f"generation-{doc['created']}-{doc['digest']}.json").write_bytes(wu._recovery_bytes(doc))
            before = {p:p.read_bytes() for p in directory.iterdir()}
            with self.assertRaisesRegex(ValueError, "inventory size"):
                store.preview(self.OWNER, self.ACCOUNT)
            with self.assertRaisesRegex(ValueError, "inventory size"):
                wu.create_restore_point(root / "backups", root, root / "robot", "120.84")
            self.assertEqual({p:p.read_bytes() for p in directory.iterdir()}, before)
            self.assertFalse(list((root / "backups").glob("*.zip")))

    def test_retention_and_updater_archive_include_only_verified_recovery(self):
        with TemporaryDirectory() as tmp:
            home = Path(tmp) / "app"
            store = wu.WorkspaceRecovery(home)
            expected = None
            for n in range(1, 6):
                receipt = store.capture(self.OWNER, self.ACCOUNT, self.values(n), expected)
                expected = receipt["digest"]
            paths = store._generations(wu._recovery_scope(self.OWNER, self.ACCOUNT))
            self.assertEqual(len(paths), wu.RECOVERY_RETAIN)
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], self.values(5))
            (paths[0].parent / "cookies.json").write_text("not a recovery generation")
            backup = wu.create_restore_point(home / "backups", home, Path(tmp) / "robot", "120.83")
            wu.verify_restore_point(backup)
            with zipfile.ZipFile(backup) as z:
                recovery = [name for name in z.namelist() if name.startswith("app/recovery/")]
                self.assertEqual(len(recovery), wu.RECOVERY_RETAIN)
                self.assertFalse(any("cookies" in name for name in recovery))
            paths[0].write_text("{}")
            with self.assertRaises(ValueError):
                wu.create_restore_point(home / "backups", home, Path(tmp) / "robot", "120.83")

    def test_update_inventory_cannot_adopt_replacement_after_semantic_verification(self):
        # Inject a concurrent change after each canonical reader returns:
        # its own pre/post stat checks have already completed.
        for ledger in ("generation", "restore-intent"):
            with self.subTest(ledger=ledger), TemporaryDirectory() as tmp:
                home = Path(tmp) / "app"
                store = wu.WorkspaceRecovery(home)
                digest = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)["digest"]
                scope = wu._recovery_scope(self.OWNER, self.ACCOUNT)
                generation = store._generations(scope)[0]
                other = wu.WorkspaceRecovery(home, "secondary")
                other.capture(self.OWNER, self.ACCOUNT, self.values(2), None)
                other_file = other._generations(scope)[0]
                other_before = other_file.read_bytes()
                self._observed(store, "begin_restore", self.OWNER, self.ACCOUNT, digest)
                self._observed(store, "abandon_restore", self.OWNER, self.ACCOUNT, digest,
                               "abandon_restore_intent")
                marker = generation.parent / "restore-intent.json"
                target, reader = ((generation, "_read_recovery") if ledger == "generation"
                                  else (marker, "_read_restore_state"))
                original = getattr(wu, reader)
                previous = target.read_bytes()
                replacement = b'{"invalid_concurrent_replacement":true}'
                def change_after_read(path, *args, **kwargs):
                    verified = original(path, *args, **kwargs)
                    if path == target:
                        path.write_bytes(replacement)
                    return verified
                backup = wu.create_restore_point(home / "backups", home, Path(tmp) / "robot", "120.83")
                wu.verify_restore_point(backup)
                backup_before = backup.read_bytes()
                # The original inventory admitted the replacement fingerprint.
                with patch.object(wu, reader, side_effect=change_after_read):
                    with self.assertRaisesRegex(ValueError, "backup sources changed"):
                        wu._restore_inventory(home, Path(tmp) / "robot")
                target.write_bytes(previous)
                with patch.object(wu, reader, side_effect=change_after_read):
                    with self.assertRaisesRegex(ValueError, "backup sources changed"):
                        wu.create_restore_point(home / "backups", home, Path(tmp) / "robot", "120.83")
                self.assertEqual(target.read_bytes(), replacement)
                self.assertEqual(other_file.read_bytes(), other_before)
                self.assertEqual(list((home / "backups").iterdir()), [backup])
                self.assertEqual(backup.read_bytes(), backup_before)
                # Only the synthetic writer restores its own fixture bytes.
                target.write_bytes(previous)
                wu.verify_restore_point(wu.create_restore_point(
                    home / "backups", home, Path(tmp) / "robot", "120.83"))

    def test_partial_nonempty_history_cannot_rotate_full_generation(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            full = self.values(5)
            receipt = store.capture(self.OWNER, self.ACCOUNT, full, None)
            for key in (self.PROTECTED, self.REVIEW):
                reduced = dict(full)
                reduced[key] = self.values(1)[key]
                with self.subTest(key=key), self.assertRaisesRegex(ValueError, "would remove saved"):
                    store.capture(self.OWNER, self.ACCOUNT, reduced, receipt["digest"])
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], full)

    def test_recovery_bridge_requires_token_and_uses_native_slot(self):
        import http.client
        import threading
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            updater = wu.WindowsUpdater("120.83", root / "app", root / "robots", workspace="secondary")
            server = build_server(Collector(root / "robots", root / "chrome"), "fixture-capability", 0, updater=updater)
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            def post(action, body, token="fixture-capability", origin="null"):
                connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                try:
                    connection.request("POST", "/api/recovery/" + action, json.dumps(body),
                                       {"X-IGC-Bridge-Token": token, "Origin": origin,
                                        "Content-Type": "application/json"})
                    response = connection.getresponse()
                    return response.status, json.loads(response.read())
                finally:
                    connection.close()
            scope = {"owner": self.OWNER, "account": self.ACCOUNT}
            try:
                self.assertEqual(post("capture", {**scope, "values": self.values(), "expected": None}, token="wrong")[0], 403)
                self.assertEqual(post("capture", {**scope, "values": self.values(), "expected": None}, origin="https://example.invalid")[0], 403)
                self.assertIsNone(updater.recovery.preview(self.OWNER, self.ACCOUNT)["generation"])
                initial_revision = post("capture-status", scope)[1]["restore_revision"]
                self.assertEqual(post("capture", {**scope, "values": self.values(), "expected": None})[0], 400)
                self.assertIsNone(updater.recovery.preview(self.OWNER, self.ACCOUNT)["generation"])
                status, receipt = post("capture", {**scope, "values": self.values(), "expected": None, "workspace": "primary", "revision": initial_revision})
                self.assertEqual(status, 200)
                self.assertEqual(receipt["scope"], scope)
                self.assertEqual(receipt["revision"], initial_revision)
                self.assertIsNone(receipt["expected"])
                self.assertEqual(post("preview", scope)[1]["generation"]["digest"], receipt["digest"])
                begun = post("begin-restore", {**scope, "generation":receipt["digest"], "revision":initial_revision})[1]
                self.assertEqual(post("abandon-restore", {**scope, "generation":receipt["digest"],
                    "revision":begun["revision"], "confirmation":"abandon_restore_intent"})[0],200)
                stale = {**scope, "values":self.values(2), "expected":receipt["digest"], "revision":initial_revision}
                self.assertEqual(post("capture", stale)[0],400)
                self.assertEqual(post("preview", scope)[1]["generation"]["values"],self.values())
                fresh = post("capture-status", scope)[1]["restore_revision"]
                self.assertNotEqual(initial_revision,fresh)
                self.assertTrue(post("capture", {**stale, "values":self.values(), "revision":fresh})[1]["unchanged"])
                inventory=post("generations",scope)
                self.assertEqual(inventory[0],200)
                self.assertEqual(inventory[1]["entries"][0]["digest"],receipt["digest"])
                self.assertNotIn("values",inventory[1]["entries"][0])
                self.assertEqual(post("export-generation",{**scope,"generation":receipt["digest"]})[1]["generation"]["values"],self.values())
                self.assertEqual(post("export-generation",{**scope,"account":"ig_fixture_b","generation":receipt["digest"]})[0],400)
                self.assertEqual(post("generations",scope,token="wrong")[0],403)
                # Detached export shares the token/origin/slot boundary and
                # cannot rotate an existing recovery even if live differs.
                live={**scope,"values":self.values(2)}
                self.assertEqual(post("export-live",live,token="wrong")[0],403)
                self.assertEqual(post("export-live",live,origin="https://example.invalid")[0],403)
                code, detached=post("export-live",live)
                self.assertEqual(code,200)
                self.assertEqual(detached["generation"]["values"],live["values"])
                self.assertEqual(post("preview",scope)[1]["generation"]["digest"],receipt["digest"])
                self.assertEqual(post("export-live",{**scope,"values":{"cookies":"[]"}})[0],400)
                compare={**live,"generation":receipt["digest"]}
                self.assertEqual(post("compare-live",compare,token="wrong")[0],403)
                self.assertEqual(post("compare-live",compare,origin="https://example.invalid")[0],403)
                code,report=post("compare-live",compare)
                self.assertEqual(code,200)
                self.assertEqual(report["saved_digest"],receipt["digest"])
                self.assertEqual(post("compare-live",{**compare,"account":"ig_fixture_b"})[0],400)
                self.assertEqual(post("preview",scope)[1]["generation"]["digest"],receipt["digest"])
                compact=post("capture-status",scope)
                self.assertEqual(compact[0],200)
                self.assertEqual(compact[1]["generation"]["digest"],receipt["digest"])
                self.assertEqual(compact[1]["generation"]["values"],{})
                with patch.object(wu,"RECOVERY_SMALL_REQUEST_LIMIT",1024):
                    self.assertEqual(post("capture-status",{**scope,"oversized":"x"*2048})[0],400)
                self.assertEqual(post("capture-status",scope)[0],200)
                entered, release = threading.Event(), threading.Event()
                original = updater.recovery.capture_status
                def hold(*args):
                    entered.set()
                    if not release.wait(4):
                        raise ValueError("Fixture timed out")
                    return original(*args)
                results=[]
                with patch.object(updater.recovery,"capture_status",side_effect=hold):
                    inflight=threading.Thread(target=lambda:results.append(post("capture-status",scope)),daemon=True)
                    inflight.start()
                    try:
                        self.assertTrue(entered.wait(3))
                        self.assertEqual(post("capture-status",scope)[0],409)
                    finally:
                        release.set()
                        inflight.join(timeout=5)
                self.assertEqual(results[0][0],200)
                self.assertEqual(post("capture-status",scope)[0],200)
                self.assertIsNone(wu.WorkspaceRecovery(root / "app", "primary").preview(self.OWNER, self.ACCOUNT)["generation"])
                self.assertIsNone(post("preview", {**scope, "account": "ig_fixture_b"})[1]["generation"])
                self.assertEqual(post("capture", {**scope, "values": self.values(2), "expected": None})[0], 400)
            finally:
                server.shutdown()
                server.server_close()
                worker.join(timeout=5)


    def test_setup_and_recovery_share_admission_and_fence_mutations_until_exit(self):
        import http.client
        import threading
        from unittest.mock import Mock
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            updater=wu.WindowsUpdater("120.83",root/"app",root/"robots")
            installer=root/"Setup.exe"; installer.write_bytes(b"verified")
            updater.downloaded=installer; updater.expected_sha=hashlib.sha256(b"verified").hexdigest()
            updater.state["status"]="ready_to_install"
            server=build_server(Collector(root/"robots",root/"chrome"),"fixture-capability",0,updater=updater)
            worker=threading.Thread(target=server.serve_forever,daemon=True); worker.start()
            def post(path, body):
                connection=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=10)
                try:
                    connection.request("POST",path,json.dumps(body),{"X-IGC-Bridge-Token":"fixture-capability","Origin":"null","Content-Type":"application/json"})
                    response=connection.getresponse()
                    return response.status,json.loads(response.read())
                finally:
                    connection.close()
            scope={"owner":self.OWNER,"account":self.ACCOUNT}
            entered=threading.Event(); release=threading.Event()
            process=Mock(); process.poll.return_value=None
            original=wu._create_restore_point
            def hold_backup(*args):
                backup=original(*args)
                entered.set()
                if not release.wait(6):
                    raise ValueError("Fixture backup timeout")
                return backup
            try:
                revision=post("/api/recovery/capture-status",scope)[1]["restore_revision"]
                first=post("/api/recovery/capture",{**scope,"values":self.values(),"expected":None,"revision":revision})[1]
                begin={**scope,"generation":first["digest"],"revision":revision}
                capture={**scope,"values":self.values(2),"expected":first["digest"],"revision":revision}
                install={"confirm":"run_installer"}
                # A recovery request holding the admission gate rejects Setup.
                original_status=updater.recovery.capture_status
                def hold_status(*args):
                    entered.set()
                    if not release.wait(6):
                        raise ValueError("Fixture recovery timeout")
                    return original_status(*args)
                results=[]
                with (patch.object(updater.recovery,"capture_status",side_effect=hold_status),
                      patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(wu.subprocess,"Popen",return_value=process) as launch):
                    pending=threading.Thread(target=lambda:results.append(post("/api/recovery/capture-status",scope)),daemon=True); pending.start()
                    try:
                        self.assertTrue(entered.wait(3))
                        self.assertEqual(post("/api/update/install",install)[0],409)
                        launch.assert_not_called()
                    finally:
                        release.set(); pending.join(8)
                    self.assertEqual(results[0][0],200)
                # Native filesystem failures must have a bounded JSON error,
                # not an interrupted HTTP response or a false launch.
                with (patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(wu.os,"fsync",side_effect=OSError("fixture flush failure")),
                      patch.object(wu.subprocess,"Popen") as launch):
                    code,error=post("/api/update/install",install)
                    self.assertEqual(code,400)
                    self.assertIn("backup could not be written",error["error"])
                    self.assertNotIn("fixture flush failure",error["error"])
                    launch.assert_not_called()
                self.assertEqual(updater.snapshot()["status"],"ready_to_install")
                entered.clear(); release.clear(); results.clear()
                # Hold after a real verified backup, before launching Setup.
                with (patch.object(wu,"_create_restore_point",side_effect=hold_backup),
                      patch.object(wu,"running_on_windows",return_value=True),
                      patch.object(wu.subprocess,"Popen",return_value=process) as launch):
                    pending=threading.Thread(target=lambda:results.append(post("/api/update/install",install)),daemon=True); pending.start()
                    try:
                        self.assertTrue(entered.wait(3))
                        self.assertEqual(post("/api/recovery/begin-restore",begin)[0],409)
                        self.assertEqual(post("/api/recovery/capture",capture)[0],409)
                        self.assertEqual(post("/api/update/install",install)[0],409)
                        self.assertIsNone(updater.recovery.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
                        launch.assert_not_called()
                    finally:
                        release.set(); pending.join(8)
                    self.assertEqual(results[0][0],200)
                    launch.assert_called_once()
                # The HTTP admission gate is now free, but live Setup still
                # owns mutation admission; read-only evidence is accessible.
                self.assertEqual(post("/api/recovery/preview",scope)[0],200)
                self.assertEqual(post("/api/recovery/export-generation",{**scope,"generation":first["digest"]})[0],200)
                for endpoint,body in (("capture",capture),("begin-restore",begin),
                    ("adopt-import",scope),("finish-restore",scope),("abandon-restore",scope)):
                    self.assertEqual(post("/api/recovery/"+endpoint,body)[0],409,endpoint)
                before=updater.recovery.preview(self.OWNER,self.ACCOUNT)
                self.assertEqual(before["generation"]["digest"],first["digest"])
                self.assertIsNone(before["restore_pending"])
                process.poll.return_value=0
                self.assertEqual(post("/api/recovery/capture",capture)[0],200)
                self.assertEqual(updater.snapshot()["status"],"installer_exited")
                self.assertEqual(updater.recovery.preview(self.OWNER,self.ACCOUNT)["generation"]["values"],self.values(2))
            finally:
                release.set(); server.shutdown(); server.server_close(); worker.join(5)

    def test_export_import_roundtrip_and_rejects_scope_tamper_and_duplicates(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = wu.WorkspaceRecovery(root / "source")
            source.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            doc = source.preview(self.OWNER, self.ACCOUNT)["generation"]
            raw = json.dumps(doc)
            target = wu.WorkspaceRecovery(root / "target")
            inspected = target.inspect_import(self.OWNER, self.ACCOUNT, raw)
            self.assertEqual(inspected["generation"], doc)
            self.assertIsNone(target.preview(self.OWNER, self.ACCOUNT)["generation"])
            with self.assertRaises(ValueError):
                target.inspect_import(self.OWNER, "ig_fixture_b", raw)
            for bad in [raw.replace('"schema": 1', '"schema": 1, "schema": 1'),
                        raw.replace("fixture_1", "fixture_X"),
                        raw.replace('"schema": 1', '"schema": true')]:
                with self.subTest(bad=bad[:50]), self.assertRaises(ValueError):
                    target.inspect_import(self.OWNER, self.ACCOUNT, bad)
            result = self._observed(target,"adopt_import",self.OWNER, self.ACCOUNT, raw, None)
            self.assertEqual(target.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], doc["values"])
            with self.assertRaises(ValueError):
                self._observed(target,"adopt_import",self.OWNER, self.ACCOUNT, raw, None)
            self.assertEqual(target.inspect_import(self.OWNER, self.ACCOUNT, raw)["local_digest"], result["digest"])
            target.capture(self.OWNER, self.ACCOUNT, self.values(2), result["digest"])
            with self.assertRaises(ValueError):
                target.inspect_import(self.OWNER, self.ACCOUNT, raw)

    def test_recovery_requires_real_utc_calendar_timestamp(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = wu.WorkspaceRecovery(root / "app")
            first = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            doc = store.preview(self.OWNER, self.ACCOUNT)["generation"]
            def dated(stamp):
                amended = {**doc, "created": stamp}
                amended.pop("digest")
                amended["digest"] = hashlib.sha256(wu._recovery_bytes(amended)).hexdigest()
                return amended
            # A valid leap day remains portable. Zero year, invalid dates,
            # hours and leap seconds must not pass merely by matching a hash.
            good = dated("20240229010203999999")
            self.assertEqual(store.inspect_import(self.OWNER, self.ACCOUNT, json.dumps(good))["generation"], good)
            for stamp in ("00000101000000000000", "20260229000000000000",
                          "20261301000000000000", "20261230240000000000",
                          "20261231235960000000", "99999999999999999999"):
                with self.subTest(stamp=stamp), self.assertRaises(ValueError):
                    store.inspect_import(self.OWNER, self.ACCOUNT, json.dumps(dated(stamp)))
            # A self-consistent corrupt/newer local generation must not
            # masquerade as the latest valid backup or authorize Setup.
            bad = dated("99999999999999999999")
            directory = store._directory(wu._recovery_scope(self.OWNER, self.ACCOUNT))
            path = directory / f"generation-{bad['created']}-{bad['digest']}.json"
            original = wu._recovery_bytes(bad)
            path.write_bytes(original)
            preview = store.preview(self.OWNER, self.ACCOUNT)
            self.assertEqual(preview["corrupt_newer"], 1)
            self.assertEqual(preview["generation"]["digest"], first["digest"])
            with self.assertRaises(ValueError):
                store.capture(self.OWNER, self.ACCOUNT, self.values(2), first["digest"])
            with self.assertRaises(ValueError):
                wu.create_restore_point(root / "backups", root / "app", root / "robots", "120.96")
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(store.list_generations(self.OWNER, self.ACCOUNT)["entries"][0]["status"], "unreadable")

    def test_focus_evidence_is_not_an_active_batch_and_audit_history_cannot_shrink(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            values = {**self.values(),
                      wu.RECOVERY_FOCUS: '{"storageFormat":4,"rows":[["fixture_1"]]}',
                      wu.RECOVERY_AUDIT: json.dumps([{"id":"event-a","action":"reviewed","ts":1}])}
            receipt = store.capture(self.OWNER, self.ACCOUNT, values, None)
            for invalid in [{**values,"ig_v68_active_focus_batch":"{}"},
                            {**values,wu.RECOVERY_AUDIT:'[{"id":"event-b","action":"reviewed","ts":2}]'},
                            {**values,wu.RECOVERY_AUDIT:'[{"id":"event-a","action":"reviewed","ts":1},{"id":"event-a","action":"opened","ts":2}]'},
                            {**values,wu.RECOVERY_AUDIT:'[{"id":"event-a","action":"opened","ts":1}]'}]:
                with self.assertRaises(ValueError):
                    store.capture(self.OWNER, self.ACCOUNT, invalid, receipt["digest"])
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], values)


    def test_interrupted_restore_fences_capture_and_update_until_verified_readback(self):
        with TemporaryDirectory() as tmp:
            home = Path(tmp) / "app"
            store = wu.WorkspaceRecovery(home)
            receipt = store.capture(self.OWNER, self.ACCOUNT, self.values(), None)
            digest = receipt["digest"]
            with patch.object(wu.os, "replace", side_effect=OSError("fixture disk failure")):
                with self.assertRaises(OSError):
                    self._observed(store,"begin_restore",self.OWNER, self.ACCOUNT, digest)
            self.assertIsNone(store.preview(self.OWNER, self.ACCOUNT)["restore_pending"])
            self._observed(store,"begin_restore",self.OWNER, self.ACCOUNT, digest)
            reopened = wu.WorkspaceRecovery(home)
            self.assertEqual(reopened.preview(self.OWNER, self.ACCOUNT)["restore_pending"], digest)
            self.assertEqual(self._observed(reopened,"begin_restore",self.OWNER, self.ACCOUNT, digest)["generation"], digest)
            with self.assertRaises(ValueError):
                reopened.capture(self.OWNER, self.ACCOUNT, self.values(2), digest)
            with self.assertRaises(ValueError):
                self._observed(reopened,"finish_restore",self.OWNER, self.ACCOUNT, digest, {}, [])
            with self.assertRaises(ValueError):
                wu.create_restore_point(home / "backups", home, Path(tmp) / "robot", "120.83")
            with self.assertRaises(ValueError):
                self._observed(reopened,"abandon_restore",self.OWNER, self.ACCOUNT, digest, "no")
            self._observed(reopened,"finish_restore",self.OWNER, self.ACCOUNT, digest, self.values(), [])
            self.assertIsNone(reopened.preview(self.OWNER, self.ACCOUNT)["restore_pending"])
            self.assertEqual(reopened.preview(self.OWNER, self.ACCOUNT)["generation"]["digest"], digest)
            wu.verify_restore_point(wu.create_restore_point(home / "backups", home, Path(tmp) / "robot", "120.83"))

    def test_large_recovery_preserves_existing_schema_and_roundtrips_compact_document(self):
        # Synthetic audit data > old 8 MiB aggregate cap. No user data,
        # no browser quota claim: these are normalized native ledger bytes.
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = wu.WorkspaceRecovery(root / "source")
            values = self.values()
            first = source.capture(self.OWNER, self.ACCOUNT, values, None)
            # Unicode and escaping exercise the document/transport budgets.
            rows = [{"id": f"large-{i}", "action": "reviewed", "ts": i+1,
                     "details": {"label": ("fixture \" \\ é " * 1100)}}
                    for i in range(520)]
            values = {**values, wu.RECOVERY_AUDIT: json.dumps(rows, ensure_ascii=False)}
            self.assertGreater(len(wu._recovery_bytes(values)), 8 * 1024 * 1024)
            self.assertLess(len(wu._recovery_bytes(values)), wu.RECOVERY_LIMIT)
            receipt = source.capture(self.OWNER, self.ACCOUNT, values, first["digest"])
            doc = source.preview(self.OWNER, self.ACCOUNT)["generation"]
            self.assertEqual(doc["schema"], 1)
            raw = json.dumps(doc, ensure_ascii=False, separators=(",", ":"))
            self.assertLessEqual(len(raw.encode("utf-8")), wu.RECOVERY_DOCUMENT_LIMIT)
            self.assertLessEqual(len(json.dumps({"owner":self.OWNER,"account":self.ACCOUNT,
                                                  "raw":raw}, ensure_ascii=True).encode()),
                                 wu.RECOVERY_TRANSPORT_LIMIT)
            # Exercise the real bounded loopback import/adopt transport, not
            # merely the Python document codec with an oversized fixture.
            import http.client
            import threading
            updater = wu.WindowsUpdater("120.83",root / "target",root / "robot")
            server=build_server(Collector(root / "robot",root / "chrome"),"fixture-capability",0,updater=updater)
            thread=threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            def post(action, data):
                con=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=90)
                try:
                    con.request("POST","/api/recovery/"+action,json.dumps(data,ensure_ascii=False).encode("utf-8"),
                                {"X-IGC-Bridge-Token":"fixture-capability","Origin":"null","Content-Type":"application/json"})
                    response=con.getresponse()
                    payload=json.loads(response.read())
                    self.assertEqual(response.status,200,payload.get("error"))
                    return payload
                finally:
                    con.close()
            scope={"owner":self.OWNER,"account":self.ACCOUNT}
            try:
                self.assertEqual(post("inspect-import",{**scope,"raw":raw})["generation"]["digest"],receipt["digest"])
                post("adopt-import",{**scope,"raw":raw,"expected":None,"revision":post("preview",scope)["restore_revision"]})
                self.assertEqual(post("preview",scope)["generation"]["values"],values)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=5)
            # Both original generations remain readable; no migration rewrite.
            self.assertEqual(len(source._generations(wu._recovery_scope(self.OWNER,self.ACCOUNT))),2)
            compact = source.capture_status(self.OWNER,self.ACCOUNT)
            self.assertEqual(compact["generation"]["digest"],receipt["digest"])
            self.assertNotIn(wu.RECOVERY_AUDIT,compact["generation"]["values"])
            self.assertLess(len(json.dumps(compact)),1024)
            self.assertIsNone(source.capture_status(self.OWNER,"ig_fixture_b")["generation"])
            with patch.object(wu,"RECOVERY_LIMIT",1024):
                with self.assertRaisesRegex(ValueError,"normalized-data limit"):
                    source.capture(self.OWNER,self.ACCOUNT,values,receipt["digest"])
            self.assertEqual(source.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],receipt["digest"])

    def test_compact_capture_status_preserves_archived_focus_and_pending_intent(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            values = {**self.values(), wu.RECOVERY_FOCUS:'{"rows":[["fixture_a"]]}',
                      wu.RECOVERY_COUNTS:'{"latest":[],"history":[]}'}
            receipt=store.capture(self.OWNER,self.ACCOUNT,values,None)
            status=store.capture_status(self.OWNER,self.ACCOUNT)
            self.assertEqual(status["generation"]["values"],{wu.RECOVERY_FOCUS:values[wu.RECOVERY_FOCUS]})
            self.assertTrue(status["generation"]["has_counts"])
            self.assertNotIn(self.PROTECTED,status["generation"]["values"])
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,receipt["digest"])
            self.assertEqual(store.capture_status(self.OWNER,self.ACCOUNT)["restore_pending"],receipt["digest"])

    def test_restore_intent_is_scope_bound_and_explicit_abandon_preserves_data(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            values = {**self.values(), wu.RECOVERY_AUDIT: '[{"id":"a","action":"reviewed","ts":1}]'}
            digest = store.capture(self.OWNER, self.ACCOUNT, values, None)["digest"]
            self._observed(store,"begin_restore",self.OWNER, self.ACCOUNT, digest)
            self.assertIsNone(store.preview(self.OWNER, "ig_fixture_b")["restore_pending"])
            with self.assertRaises(ValueError):
                self._observed(store,"finish_restore",self.OWNER, self.ACCOUNT, digest, self.values(), [])
            with self.assertRaises(ValueError):
                self._observed(store,"abandon_restore",self.OWNER, "ig_fixture_b", digest, "abandon_restore_intent")
            self._observed(store,"abandon_restore",self.OWNER, self.ACCOUNT, digest, "abandon_restore_intent")
            self.assertEqual(store.preview(self.OWNER, self.ACCOUNT)["generation"]["values"], values)


    def test_missing_or_corrupt_pending_generation_never_substitutes_another(self):
        for mode in ("missing", "corrupt", "newer"):
            with self.subTest(mode=mode), TemporaryDirectory() as tmp:
                root=Path(tmp)
                store=wu.WorkspaceRecovery(root/"app")
                first=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
                pending=store.capture(self.OWNER,self.ACCOUNT,self.values(2),first)["digest"]
                self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,pending)
                scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
                original=store._generations(scope)[0]
                if mode=="missing":
                    original.rename(root/"fixture-displaced.json")
                elif mode=="corrupt":
                    original.write_text("{}")
                else:
                    donor=wu.WorkspaceRecovery(root/"donor")
                    donor.capture(self.OWNER,self.ACCOUNT,self.values(3),None)
                    newer=donor._generations(scope)[0]
                    self.assertGreater(newer.name, original.name)
                    (original.parent/newer.name).write_bytes(newer.read_bytes())
                before={p.name:p.read_bytes() for p in store._generations(scope)}
                for reader in (store.preview,store.capture_status):
                    status=reader(self.OWNER,self.ACCOUNT)
                    self.assertTrue(status["restore_blocked"])
                    self.assertIsNone(status["generation"])
                    self.assertEqual(status["restore_pending"],pending)
                for operation in (
                    lambda:self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,first),
                    lambda:self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,pending,self.values(2),[]),
                    lambda:store.capture(self.OWNER,self.ACCOUNT,self.values(3),None),
                    lambda:store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(store.export_generation(self.OWNER,self.ACCOUNT,first)["generation"])),
                    lambda:wu.create_restore_point(root/"backup",root/"app",root/"robot","120.83"),
                    lambda:self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,first,"abandon_restore_intent"),
                    lambda:self._observed(store,"abandon_restore",self.OWNER,"ig_fixture_b",pending,"abandon_restore_intent")):
                    with self.assertRaises(ValueError):
                        operation()
                self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,first)["generation"]["digest"],first)
                self.assertIsNone(store.preview(self.OWNER,"ig_fixture_b")["restore_pending"])
                self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,pending,"abandon_restore_intent")
                self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
                self.assertEqual(before,{p.name:p.read_bytes() for p in store._generations(scope)})

    def test_restore_intent_actual_read_is_bounded_and_invalid_bytes_preserved(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            digest=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest)
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            target=store._directory(scope)/"restore-intent.json"
            saved=target.read_bytes()
            class Oversized(io.BytesIO):
                def read(self, size=-1):
                    if size != 4097:
                        raise AssertionError("Restore intent read must be bounded")
                    return super().read(size)
            with patch.object(Path,"open",return_value=Oversized(b"x"*5000)):
                with self.assertRaisesRegex(ValueError,"Invalid restore intent"):
                    store._intent(scope)
            self.assertEqual(target.read_bytes(),saved)
            for raw in (b"\xff",b"{"*2000, saved.replace(digest.encode(),digest.upper().encode())):
                target.write_bytes(raw)
                with self.assertRaises(ValueError):
                    store.preview(self.OWNER,self.ACCOUNT)
                with self.assertRaises(ValueError):
                    self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent")
                self.assertEqual(target.read_bytes(),raw)
            target.write_bytes(saved)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)

    def test_recovery_inventory_bound_applies_to_all_generation_operations(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            digest=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            directory=store._directory(scope)
            for n in range(wu.RECOVERY_SCAN_LIMIT):
                (directory/f"generation-{n:020d}-{'a'*64}.json").write_text("{}")
            before={p.name:p.read_bytes() for p in directory.iterdir()}
            for operation in (
                lambda:store.preview(self.OWNER,self.ACCOUNT),
                lambda:store.capture_status(self.OWNER,self.ACCOUNT),
                lambda:store.list_generations(self.OWNER,self.ACCOUNT),
                lambda:store.export_generation(self.OWNER,self.ACCOUNT,digest),
                lambda:store.capture(self.OWNER,self.ACCOUNT,self.values(2),digest)):
                with self.assertRaisesRegex(ValueError,"inventory size"):
                    operation()
            self.assertEqual(before,{p.name:p.read_bytes() for p in directory.iterdir()})

    def test_independent_durable_restore_persists_exact_mode_and_target_proof(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root)
            row={"username":"alpha","followers":"42","following":"3","checked_at":"2026-12-09T12:00:00Z","status":"ok","source":"fixture","approximate":False}
            audit=[{"id":"a","action":"reviewed","ts":1}]
            counts={"latest":[row],"history":[row]}
            snapshot={"id":"rel_a","savedAt":"2026-12-09T12:00:00Z","following":[["alpha",1]],"followers":[],"pending":[]}
            # Snapshot identity format is checked by the real validator.
            values={**self.values(),wu.RECOVERY_AUDIT:json.dumps(audit),wu.RECOVERY_SNAPSHOTS:json.dumps([snapshot]),wu.RECOVERY_COUNTS:json.dumps(counts)}
            digest=store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            directory=store._directory(scope)
            originals={p.name:p.read_bytes() for p in store._generations(scope)}
            cases=[
                ("audit-only", [audit[0]["id"]], [], None, {wu.RECOVERY_AUDIT:audit}),
                ("snapshots-only", [], [snapshot["id"]], None, {wu.RECOVERY_SNAPSHOTS:[snapshot]}),
                ("counts-only", [], [], {"latest":["alpha"],"history":[["alpha",row["checked_at"],"42","3"]]}, {wu.RECOVERY_COUNTS:counts}),
            ]
            for mode,ids,snaps,receipt,proof in cases:
                with self.subTest(mode=mode):
                    self.assertEqual(self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest,mode)["mode"],mode)
                    store=wu.WorkspaceRecovery(root)
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_mode"],mode)
                    self.assertEqual(store.capture_status(self.OWNER,self.ACCOUNT)["restore_mode"],mode)
                    intent=store._intent(scope)
                    self.assertEqual(intent["schema"],3)
                    self.assertEqual(intent["mode"],mode)
                    with self.assertRaises(ValueError):
                        self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent")
                    with self.assertRaises(ValueError):
                        self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent","different-mode")
                    self.assertEqual(store._intent(scope),intent)
                    with self.assertRaises(ValueError):
                        self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest,"full")
                    with self.assertRaises(ValueError):
                        self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest,"bogus")
                    with self.assertRaises(ValueError):
                        self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,{},ids,snaps,receipt,proof)
                    with self.assertRaises(ValueError):
                        self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),ids,snaps,receipt,proof,mode)
                    with self.assertRaises(ValueError):
                        self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,{},ids,snaps,receipt,{},mode)
                    with self.assertRaises(ValueError):
                        store.capture(self.OWNER,self.ACCOUNT,values,digest)
                    with self.assertRaises(ValueError):
                        wu.create_restore_point(root/"backup",root,root/"robot","120.83")
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
                    self.assertEqual(self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,{},ids,snaps,receipt,proof,mode),
                                     {"generation":digest,"pending":False,"mode":mode,"revision":intent["revision"]})
                    self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
                    self.assertEqual(originals,{p.name:p.read_bytes() for p in store._generations(scope)})
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest)
            self.assertEqual(store._intent(scope)["schema"],3)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_mode"],"full")
            self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent")
            self.assertTrue((directory/"restore-intent.json").exists())
            self.assertIsNone(store._intent(scope))

    def test_selective_ordinary_recovery_receipts_are_exact_and_groups_complete(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root)
            opened="ig_v47_pending_opened"
            pending_meta="ig_v50_pending_review_meta"
            history="ig_v69_profile_history"
            values={**self.values(),"ig_v13_done":'["fixture_1"]',
                    opened:'["fixture_pending","fixture_unconfirmed"]',
                    pending_meta:'{"fixture_pending":{"reviewedAt":1,"decision":"keep"}}',
                    history:'{"fixture_1":{"opened":2,"reviewed":1}}',
                    "ig_v47_pending_requests":'[{"username":"fixture_old","timestamp":1}]',
                    "ig_cleaner_v96_double_check_seen":'["fixture_old"]',
                    "ig_v50_pending_snooze_map":'{"fixture_old":1}',
                    wu.RECOVERY_AUDIT:'[{"id":"audit1","action":"reviewed","ts":1}]'}
            digest=store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            original={p.name:p.read_bytes() for p in store._generations(scope)}
            cases={"protected-only":{self.PROTECTED},
                   "review-decisions-only":{self.PROTECTED,"ig_v13_done",self.REVIEW},
                   "pending-review-only":{opened,pending_meta},
                   "profile-history-only":{history}}
            for mode,keys in cases.items():
                with self.subTest(mode=mode):
                    target={key:values[key] for key in keys}
                    self.assertEqual(wu._restore_mode_values(values,mode),target)
                    idle=store.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
                    begun=store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,revision=idle)
                    store=wu.WorkspaceRecovery(root)
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_mode"],mode)
                    prior_revision=begun["revision"]
                    begun=store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,revision=prior_revision)
                    self.assertNotEqual(begun["revision"],prior_revision)
                    with self.assertRaises(ValueError):
                        store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,revision=prior_revision)
                    with self.assertRaises(ValueError):
                        store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",mode,revision=prior_revision)
                    with self.assertRaises(ValueError):
                        store.finish_restore(self.OWNER,self.ACCOUNT,digest,target,[],[],None,{},mode,revision=prior_revision)
                    for bad in ({}, {**target,"ig_v47_pending_requests":values["ig_v47_pending_requests"]},
                                {**target,next(iter(keys)):"[]"}):
                        with self.assertRaises(ValueError):
                            store.finish_restore(self.OWNER,self.ACCOUNT,digest,bad,[],[],None,{},mode,revision=begun["revision"])
                    with self.assertRaises(ValueError):
                        store.finish_restore(self.OWNER,self.ACCOUNT,digest,target,["foreign"],[],None,{},mode,revision=begun["revision"])
                    with self.assertRaises(ValueError):
                        store.finish_restore(self.OWNER,self.ACCOUNT,digest,target,[],[],None,{wu.RECOVERY_AUDIT:[]},mode,revision=begun["revision"])
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_revision"],begun["revision"])
                    with self.assertRaises(ValueError):
                        store.capture(self.OWNER,self.ACCOUNT,values,digest)
                    store.finish_restore(self.OWNER,self.ACCOUNT,digest,target,[],[],None,{},mode,revision=begun["revision"])
                    self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
                    self.assertEqual(original,{p.name:p.read_bytes() for p in store._generations(scope)})
                    with self.assertRaises(ValueError):
                        store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,revision=idle)
                    second=store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,
                        revision=store.preview(self.OWNER,self.ACCOUNT)["restore_revision"])["revision"]
                    with self.assertRaises(ValueError):
                        store.finish_restore(self.OWNER,self.ACCOUNT,digest,target,[],[],None,{},mode,revision=begun["revision"])
                    with self.assertRaises(ValueError):
                        store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",mode,revision=begun["revision"])
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_revision"],second)
                    store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",mode,revision=second)

    def test_selective_ordinary_missing_companions_and_empty_evidence(self):
        for mode,values in (
            ("review-decisions-only",{self.PROTECTED:'["fixture_1"]',"ig_v13_done":'["fixture_1"]'}),
            ("review-decisions-only",{self.PROTECTED:'["fixture_1"]',"ig_v13_done":"[]",self.REVIEW:"{}"}),
            ("pending-review-only",{"ig_v47_pending_opened":'["fixture_1"]'}),
            ("pending-review-only",{"ig_v47_pending_opened":"[]","ig_v50_pending_review_meta":"{}"}),
            ("profile-history-only",{"ig_v69_profile_history":'{"__igcHistoryCompact":3,"rows":[],"dictionary":[]}' }),
            ("protected-only",{self.PROTECTED:"[]"})):
            with self.subTest(mode=mode),self.assertRaises(ValueError):
                wu._restore_mode_values(values,mode)
        self.assertEqual(wu._restore_mode_values({"ig_v47_pending_opened":'["fixture_1"]',
            "ig_v50_pending_review_meta":"{}","ig_v47_pending_requests":'["old"]'},"pending-review-only"),
            {"ig_v47_pending_opened":'["fixture_1"]',"ig_v50_pending_review_meta":"{}"})

    def test_observed_capture_rejects_restore_aba_and_wrong_scope_without_rotation(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root)
            digest=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            before={p.name:p.read_bytes() for p in store._generations(scope)}
            observed=store.capture_status(self.OWNER,self.ACCOUNT)["restore_revision"]
            active=store.begin_restore(self.OWNER,self.ACCOUNT,digest,revision=observed)["revision"]
            store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",revision=active)
            reopened=wu.WorkspaceRecovery(root)
            wrong_account=reopened.preview(self.OWNER,"ig_fixture_b")["restore_revision"]
            wrong_slot=wu.WorkspaceRecovery(root,"secondary").preview(self.OWNER,self.ACCOUNT)["restore_revision"]
            for revision in (None,observed,active,wrong_account,wrong_slot):
                with self.subTest(revision=revision), self.assertRaisesRegex(ValueError,"revision changed"):
                    reopened.capture_observed(self.OWNER,self.ACCOUNT,self.values(2),digest,revision=revision)
                self.assertEqual({p.name:p.read_bytes() for p in reopened._generations(scope)},before)
            current=reopened.capture_status(self.OWNER,self.ACCOUNT)["restore_revision"]
            receipt=reopened.capture_observed(self.OWNER,self.ACCOUNT,self.values(2),digest,revision=current)
            self.assertEqual(receipt["scope"],scope)
            self.assertEqual(receipt["expected"],digest)
            self.assertEqual(receipt["revision"],current)
            self.assertNotEqual(receipt["digest"],digest)
            self.assertEqual(reopened.preview(self.OWNER,self.ACCOUNT)["generation"]["values"],self.values(2))

    def test_restore_revision_rejects_all_stale_lifecycle_requests(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root)
            audit=[{"id":"a","action":"reviewed","ts":1}]
            snapshot={"id":"rel_a","savedAt":"2026-12-09T12:00:00Z","following":[["alpha",1]],"followers":[],"pending":[]}
            row={"username":"alpha","followers":"42","following":"3","checked_at":"2026-12-09T12:00:00Z","status":"ok","source":"fixture","approximate":False}
            counts={"latest":[row],"history":[row]}
            values={**self.values(),wu.RECOVERY_AUDIT:json.dumps(audit),wu.RECOVERY_SNAPSHOTS:json.dumps([snapshot]),wu.RECOVERY_COUNTS:json.dumps(counts)}
            digest=store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals={p.name:p.read_bytes() for p in store._generations(scope)}
            receipt={"latest":["alpha"],"history":[["alpha",row["checked_at"],"42","3"]]}
            for mode in ("full","audit-only","snapshots-only","counts-only"):
                with self.subTest(mode=mode):
                    idle=store.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
                    begin=lambda rev:store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,revision=rev)
                    abandon=lambda rev:store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",mode,revision=rev)
                    proof={}
                    if mode in ("full","audit-only"):proof[wu.RECOVERY_AUDIT]=audit
                    if mode in ("full","snapshots-only"):proof[wu.RECOVERY_SNAPSHOTS]=[snapshot]
                    if mode in ("full","counts-only"):proof[wu.RECOVERY_COUNTS]=counts
                    finish=lambda rev:store.finish_restore(self.OWNER,self.ACCOUNT,digest,self.values() if mode=="full" else {},
                        ["a"] if wu.RECOVERY_AUDIT in proof else [],["rel_a"] if wu.RECOVERY_SNAPSHOTS in proof else [],
                        receipt if wu.RECOVERY_COUNTS in proof else None,proof,mode,revision=rev)
                    with self.assertRaises(ValueError):begin(None)
                    first=begin(idle)["revision"]
                    self.assertNotEqual(first,idle)
                    store=wu.WorkspaceRecovery(root)
                    resumed=begin(first)["revision"]
                    self.assertNotEqual(resumed,first)
                    for replay in (lambda:abandon(first),lambda:finish(first),lambda:begin(first)):
                        with self.assertRaises(ValueError):replay()
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_revision"],resumed)
                    with self.assertRaises(ValueError):begin(idle)
                    abandon(resumed)
                    next_idle=store.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
                    self.assertNotEqual(next_idle,idle)
                    with self.assertRaises(ValueError):begin(idle)
                    second=begin(next_idle)["revision"]
                    self.assertNotEqual(second,first)
                    for replay in (lambda:abandon(first),lambda:finish(first),lambda:begin(first)):
                        with self.assertRaises(ValueError):replay()
                    self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_revision"],second)
                    with self.assertRaises(ValueError):finish(None)
                    finish(second)
                    with self.assertRaises(ValueError):begin(next_idle)
                    self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
                    self.assertEqual(originals,{p.name:p.read_bytes() for p in store._generations(scope)})
            point=wu.create_restore_point(root/"backups",root,root/"robot","120.83")
            wu.verify_restore_point(point)
            with zipfile.ZipFile(point) as backup:
                self.assertTrue(any(name.endswith("/restore-intent.json") for name in backup.namelist()))

    def test_terminal_disk_failure_keeps_exact_pending_state_and_idle_corruption_blocks_update(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root/"app")
            digest=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            initial=store.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
            active=store.begin_restore(self.OWNER,self.ACCOUNT,digest,revision=initial)["revision"]
            state=store._directory(scope)/"restore-intent.json"
            before=state.read_bytes()
            with patch.object(wu.os,"replace",side_effect=OSError("fixture terminal disk failure")):
                with self.assertRaises(OSError):
                    store.finish_restore(self.OWNER,self.ACCOUNT,digest,self.values(),[],revision=active)
                with self.assertRaises(OSError):
                    store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",revision=active)
            self.assertEqual(state.read_bytes(),before)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_revision"],active)
            store.finish_restore(self.OWNER,self.ACCOUNT,digest,self.values(),[],revision=active)
            idle=state.read_bytes()
            self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
            self.assertNotEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_revision"],active)
            state.write_bytes(idle.replace(b'"workspace":"primary"',b'"workspace":"secondary"'))
            corrupt=state.read_bytes()
            with self.assertRaises(ValueError):
                store.preview(self.OWNER,self.ACCOUNT)
            with self.assertRaises(ValueError):
                wu.create_restore_point(root/"backup",root/"app",root/"robot","120.83")
            self.assertEqual(state.read_bytes(),corrupt)
            state.write_bytes(idle)
            wu.verify_restore_point(wu.create_restore_point(root/"backup",root/"app",root/"robot","120.83"))

    def test_stale_import_adoption_cannot_bypass_restore_revision(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            digest=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            doc=store.preview(self.OWNER,self.ACCOUNT)["generation"]
            raw=json.dumps(doc)
            rev=store.inspect_import(self.OWNER,self.ACCOUNT,raw)["restore_revision"]
            active=store.begin_restore(self.OWNER,self.ACCOUNT,digest,revision=rev)["revision"]
            store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",revision=active)
            with self.assertRaises(ValueError):
                store.adopt_import(self.OWNER,self.ACCOUNT,raw,digest,revision=rev)
            current=store.inspect_import(self.OWNER,self.ACCOUNT,raw)["restore_revision"]
            with self.assertRaises(ValueError):
                store.adopt_import(self.OWNER,self.ACCOUNT,raw,digest)
            self.assertTrue(store.adopt_import(self.OWNER,self.ACCOUNT,raw,digest,revision=current)["unchanged"])
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"],doc)

    def test_legacy_intent_requires_observed_revision_and_preserves_generations(self):
        for schema,mode in ((1,"full"),(2,"audit-only")):
            with self.subTest(schema=schema), TemporaryDirectory() as tmp:
                store=wu.WorkspaceRecovery(Path(tmp))
                values={**self.values(),wu.RECOVERY_AUDIT:'[{"id":"a","action":"reviewed","ts":1}]'}
                digest=store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
                scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
                path=store._directory(scope)/"restore-intent.json"
                legacy={"schema":schema,"scope":scope,"generation":digest}
                if schema==2:legacy["mode"]=mode
                path.write_bytes(wu._recovery_bytes(legacy))
                revision=store.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
                with self.assertRaises(ValueError):
                    store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode)
                self.assertEqual(json.loads(path.read_bytes()),legacy)
                resumed=store.begin_restore(self.OWNER,self.ACCOUNT,digest,mode,revision=revision)["revision"]
                self.assertNotEqual(resumed,revision)
                self.assertEqual(store._intent(scope)["schema"],3)
                with self.assertRaises(ValueError):
                    store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",mode,revision=revision)
                store.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",mode,revision=resumed)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["values"],values)

    def test_restore_revision_is_bound_to_account_and_workspace(self):
        with TemporaryDirectory() as tmp:
            primary=wu.WorkspaceRecovery(Path(tmp))
            secondary=wu.WorkspaceRecovery(Path(tmp),"secondary")
            a=primary.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
            b=primary.preview(self.OWNER,"ig_fixture_b")["restore_revision"]
            c=secondary.preview(self.OWNER,self.ACCOUNT)["restore_revision"]
            self.assertEqual(len({a,b,c}),3)
            digest=secondary.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            with self.assertRaises(ValueError):
                secondary.begin_restore(self.OWNER,self.ACCOUNT,digest,revision=a)
            active=secondary.begin_restore(self.OWNER,self.ACCOUNT,digest,revision=c)["revision"]
            with self.assertRaises(ValueError):
                primary.abandon_restore(self.OWNER,self.ACCOUNT,digest,"abandon_restore_intent",revision=active)

    def test_independent_restore_rejects_missing_empty_unknown_or_blocked_scope(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            values={**self.values(),wu.RECOVERY_AUDIT:"[]",wu.RECOVERY_COUNTS:'{"latest":[],"history":[]}'}
            digest=store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
            for mode in ("audit-only","counts-only","snapshots-only","focus-only",None,[],{}):
                with self.subTest(mode=mode),self.assertRaises(ValueError):
                    self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest,mode)
            self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
            values[wu.RECOVERY_AUDIT]='[{"id":"a","action":"reviewed","ts":1}]'
            newest=store.capture(self.OWNER,self.ACCOUNT,values,digest)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,newest,"audit-only")
            target=store._generations(wu._recovery_scope(self.OWNER,self.ACCOUNT))[0]
            target.write_text("{}")
            result=store.preview(self.OWNER,self.ACCOUNT)
            self.assertTrue(result["restore_blocked"])
            self.assertEqual(result["restore_mode"],"audit-only")
            self.assertIsNone(result["generation"])
            with self.assertRaises(ValueError):
                self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,newest,"abandon_restore_intent","counts-only")
            self.assertEqual(self._observed(store,"abandon_restore",self.OWNER,self.ACCOUNT,newest,"abandon_restore_intent","audit-only"),
                             {"generation":newest,"pending":False,"mode":"audit-only","revision":result["restore_revision"]})
            self.assertEqual(target.read_text(),"{}")

    def test_live_record_comparison_uses_identities_not_order_or_codec(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            history="ig_v69_profile_history"
            pending="ig_v47_pending_requests"
            audit=wu.RECOVERY_AUDIT
            old={self.PROTECTED:'["alpha","beta"]', self.REVIEW:'{"alpha":{"reviewedAt":1},"beta":{"reviewedAt":2}}',
                 history:'{"alpha":{"opened":1}}',pending:'[{"username":"alpha","timestamp":1}]',
                 audit:'[{"id":"a","action":"reviewed","ts":1},{"id":"b","action":"opened","ts":2}]',
                 wu.RECOVERY_FOCUS:'{"rows":[["alpha"]]}'}
            digest=store.capture(self.OWNER,self.ACCOUNT,old,None)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest)
            directory=store._directory(wu._recovery_scope(self.OWNER,self.ACCOUNT))
            before={p.name:p.read_bytes() for p in directory.iterdir()}
            # Build the exact field-mask layout from the existing codec.
            # The historical fixture must include ALL slots, even absent ones.
            opened_index=wu.HISTORY_FIELDS.index("opened")
            fields=[None]*len(wu.HISTORY_FIELDS)
            fields[opened_index]=1
            row=["alpha",1<<opened_index,*fields,{}]
            compact={"__igcHistoryCompact":2,"rows":[row]}
            malformed={"__igcHistoryCompact":2,"rows":[row[:-2]+[{}]]}
            with self.assertRaisesRegex(ValueError,"Invalid or unsupported recovery ledger"):
                store.compare_live(self.OWNER,self.ACCOUNT,{history:json.dumps(malformed)},digest)
            self.assertEqual(wu._history_records(compact),{"alpha":{"opened":1}})
            live={self.PROTECTED:'["ALPHA","gamma"]',self.REVIEW:'{"gamma":{"reviewedAt":3},"alpha":{"reviewedAt":9}}',
                  history:json.dumps(compact),pending:'[{"username":"alpha","timestamp":2}]',
                  audit:'[{"id":"b","action":"opened","ts":2},{"id":"a","action":"reviewed","ts":1}]'}
            report=store.compare_live(self.OWNER,self.ACCOUNT,live,digest)
            rows={(row["ledger"],row["part"]):row for row in report["rows"]}
            def counts(key,part="records"):
                row=rows[(key,part)]
                return tuple(row[k] for k in ("same","current_only","saved_only","changed"))
            self.assertEqual(counts(self.PROTECTED),(1,1,1,0))
            self.assertEqual(counts(self.REVIEW),(0,1,1,1))
            self.assertEqual(counts(history),(1,0,0,0))
            self.assertEqual(counts(pending),(0,0,0,1))
            self.assertEqual(counts(audit),(2,0,0,0))
            self.assertEqual(rows[(audit,"records")]["examples"],{})
            self.assertEqual(rows[(self.REVIEW,"records")]["examples"]["changed"],["alpha"])
            self.assertEqual(rows[(wu.RECOVERY_FOCUS,"opaque")]["mode"],"archive-only")
            self.assertEqual(report["saved_digest"],digest)
            self.assertEqual(before,{p.name:p.read_bytes() for p in directory.iterdir()})
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
            empty=store.compare_live(self.OWNER,self.ACCOUNT,{},digest)
            item=next(x for x in empty["rows"] if x["ledger"]==self.PROTECTED)
            self.assertFalse(item["current_present"])
            self.assertEqual(item["saved_only"],2)

    def test_sparse_v4_history_is_lossless_and_recovery_comparable(self):
        # username + reviewed + lastOpened + lastDecision + events; defaults
        # for username and lastOpened keep original type and field presence.
        mask = sum(1 << i for i in (0, 3, 6, 8, 10))
        defaults = (1 << 0) | (1 << 6)
        row = ["alpha", mask, defaults, 1, "keep", [[0, 123, 0]], {"custom": {"x": 1}}]
        v4 = {"__igcHistoryCompact": 3, "__igcHistorySparse": 4, "dictionary": [["review", {"decision": "keep"}]], "sparseRows": [row]}
        expected = {"alpha": {"username": "alpha", "reviewed": 1, "lastOpened": 0,
                              "lastDecision": "keep", "events": [{"ts": 123, "event": "review", "details": {"decision": "keep"}}],
                              "custom": {"x": 1}}}
        self.assertEqual(wu._history_records(v4), expected)
        import runpy
        legacy_reader = runpy.run_path(str(Path(__file__).parent / "fixtures" / "v12097-history-recovery.py"))["_history_records"]
        with self.assertRaises(ValueError):
            legacy_reader(v4)
        fields = [None] * len(wu.HISTORY_FIELDS)
        for index, data in ((0, "alpha"), (3, 1), (6, 0), (8, "keep"), (10, [[0, 123, 0]])):
            fields[index] = data
        legacy = {"__igcHistoryCompact": 3, "dictionary": v4["dictionary"],
                  "rows": [["alpha", mask, *fields, {"custom": {"x": 1}}]], "__igcHistoryLegacyMode": True}
        self.assertEqual(legacy_reader(legacy), expected)
        self.assertEqual(wu._history_records(legacy), expected)
        for invalid in ({"__igcHistoryCompact": 4, "rows": [row], "dictionary": v4["dictionary"]},
                        {**v4, "rows": []}, {**v4, "__igcHistorySparse": True}):
            with self.assertRaises(ValueError):
                wu._history_records(invalid)
        for invalid in ([*row[:2], 1 << 20, *row[3:]], row[:-1], [*row[:-2], [[0, 123, 99]], row[-1]]):
            with self.assertRaises(ValueError):
                wu._history_records({**v4, "sparseRows": [invalid]})
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            history = "ig_v69_profile_history"
            digest = store.capture(self.OWNER, self.ACCOUNT, {history: json.dumps(expected)}, None)["digest"]
            self._observed(store, "begin_restore", self.OWNER, self.ACCOUNT, digest)
            report = store.compare_live(self.OWNER, self.ACCOUNT, {history: json.dumps(v4)}, digest)
            line = next(r for r in report["rows"] if r["ledger"] == history)
            self.assertEqual((line["same"], line["current_only"], line["saved_only"], line["changed"]), (1, 0, 0, 0))

    def test_live_comparison_marks_ambiguous_legacy_and_caps_examples(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            old=self.values()
            digest=store.capture(self.OWNER,self.ACCOUNT,old,None)["digest"]
            live={self.PROTECTED:'["fixture_1","FIXTURE_1"]',self.REVIEW:json.dumps({f"user_{i}":{"reviewedAt":i} for i in range(30)})}
            result=store.compare_live(self.OWNER,self.ACCOUNT,live,digest)
            rows={x["ledger"]:x for x in result["rows"]}
            self.assertEqual(rows[self.PROTECTED]["mode"],"unrecognized")
            self.assertNotIn("same",rows[self.PROTECTED])
            self.assertEqual(rows[self.REVIEW]["current_only"],30)
            self.assertEqual(len(rows[self.REVIEW]["examples"]["current_only"]),8)
            with self.assertRaises(ValueError):
                store.compare_live(self.OWNER,"ig_fixture_b",live,digest)
            with self.assertRaises(ValueError):
                wu.WorkspaceRecovery(Path(tmp),"secondary").compare_live(self.OWNER,self.ACCOUNT,live,digest)
            with self.assertRaises(ValueError):
                store.compare_live(self.OWNER,self.ACCOUNT,{"cookies":"[]"},digest)
            target=store._generations(wu._recovery_scope(self.OWNER,self.ACCOUNT))[0]
            target.write_text("{}")
            with self.assertRaises(ValueError):
                store.compare_live(self.OWNER,self.ACCOUNT,live,digest)
            self.assertEqual(target.read_text(),"{}")

    def test_live_comparison_separates_latest_and_historical_counts(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            row={"username":"alpha","followers":"42","following":"3","checked_at":"2026-12-09T12:00:00Z","status":"ok","source":"fixture","approximate":False}
            changed={**row,"checked_at":"2026-12-09T13:00:00Z","followers":"43"}
            old={wu.RECOVERY_COUNTS:json.dumps({"latest":[row],"history":[row]})}
            digest=store.capture(self.OWNER,self.ACCOUNT,old,None)["digest"]
            current={wu.RECOVERY_COUNTS:json.dumps({"latest":[changed],"history":[changed,row]})}
            report=store.compare_live(self.OWNER,self.ACCOUNT,current,digest)
            rows={x["part"]:x for x in report["rows"]}
            self.assertEqual(rows["latest"]["changed"],1)
            self.assertEqual(rows["latest"]["examples"]["changed"],["alpha"])
            self.assertEqual(rows["history"]["same"],1)
            self.assertEqual(rows["history"]["current_only"],1)
            self.assertEqual(rows["history"]["examples"],{})

    def test_detached_live_evidence_export_never_replaces_saved_or_pending(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            store=wu.WorkspaceRecovery(root/"app")
            live={**self.values(2),wu.RECOVERY_AUDIT:'[{"id":"live","action":"reviewed","ts":1}]'}
            doc=store.export_live(self.OWNER,self.ACCOUNT,live)["generation"]
            self.assertFalse((root/"app").exists())
            self.assertEqual(doc["values"],live)
            self.assertEqual(wu._import_recovery(json.dumps(doc),wu._recovery_scope(self.OWNER,self.ACCOUNT)),doc)
            with self.assertRaises(ValueError):
                wu._import_recovery(json.dumps(doc),wu._recovery_scope(self.OWNER,"ig_fixture_b"))
            prior=store.capture(self.OWNER,self.ACCOUNT,self.values(),None)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,prior)
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            directory=store._directory(scope)
            target=store._generations(scope)[0]
            for corrupt in (False, True):
                if corrupt:
                    target.write_text("{}")
                original={p.name:p.read_bytes() for p in directory.iterdir()}
                detached=store.export_live(self.OWNER,self.ACCOUNT,live)["generation"]
                self.assertEqual(detached["values"],live)
                self.assertEqual(original,{p.name:p.read_bytes() for p in directory.iterdir()})
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],prior)
                with self.assertRaises(ValueError):
                    self._observed(store,"adopt_import",self.OWNER,self.ACCOUNT,json.dumps(detached),prior)
                self.assertEqual(original,{p.name:p.read_bytes() for p in directory.iterdir()})
            secondary=wu.WorkspaceRecovery(root/"app","secondary")
            checked=secondary.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(doc))
            self.assertEqual(checked["generation"],doc)
            self.assertIsNone(checked["local_digest"])
            self.assertIsNone(secondary.preview(self.OWNER,self.ACCOUNT)["generation"])

    def test_detached_live_export_rejects_empty_invalid_credentials_and_nonfinite(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)/"app"
            store=wu.WorkspaceRecovery(root)
            for values in ({}, {self.PROTECTED:"[]"}, {"igc_auth":"{}"},
                           {self.REVIEW:'{"fixture_a":{"password":"secret"}}'},
                           {self.REVIEW:'{"fixture_a":{"reviewedAt":1e999}}'},
                           {self.REVIEW:'{"fixture_a":{"reviewedAt":NaN}}'},
                           {self.PROTECTED:["fixture_a"]}):
                with self.subTest(values=values), self.assertRaises(ValueError):
                    store.export_live(self.OWNER,self.ACCOUNT,values)
                self.assertFalse(root.exists())
            with self.assertRaises(ValueError):
                store.export_live("signed_out",self.ACCOUNT,self.values())
            with patch.object(wu,"RECOVERY_LIMIT",16),self.assertRaises(ValueError):
                store.export_live(self.OWNER,self.ACCOUNT,self.values())
            self.assertFalse(root.exists())

    def test_snapshot_history_is_preserved_and_receipt_is_required(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            snapshot = {"id":"rel_fixture", "savedAt":"2026-12-09T12:00:00Z",
                        "following":[["fixture_a",1]], "followers":[], "pending":[]}
            values = {**self.values(), wu.RECOVERY_SNAPSHOTS: json.dumps([snapshot])}
            digest = store.capture(self.OWNER, self.ACCOUNT, values, None)["digest"]
            for bad in [[], [{**snapshot,"following":[["fixture_b",1]]}],
                        [snapshot,snapshot], [{**snapshot,"following":[["invalid/target",1]]}]]:
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    store.capture(self.OWNER, self.ACCOUNT,
                                  {**values,wu.RECOVERY_SNAPSHOTS:json.dumps(bad)}, digest)
            self._observed(store,"begin_restore",self.OWNER, self.ACCOUNT, digest)
            with self.assertRaises(ValueError):
                self._observed(store,"finish_restore",self.OWNER, self.ACCOUNT, digest, self.values(), [], [])
            # Matching IDs alone used to clear the native intent.
            with self.assertRaisesRegex(ValueError,"Durable recovery readback"):
                self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],["rel_fixture"])
            for incorrect in [{**snapshot,"savedAt":"2026-12-08T12:00:00Z"},{**snapshot,"following":[["fixture_b",1]]}]:
                with self.assertRaisesRegex(ValueError,"readback differs"):
                    self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],["rel_fixture"],
                                         durable_readback={wu.RECOVERY_SNAPSHOTS:[incorrect]})
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
            self._observed(store,"finish_restore",self.OWNER, self.ACCOUNT, digest, self.values(), [], ["rel_fixture"],
                                 durable_readback={wu.RECOVERY_SNAPSHOTS:[snapshot]})
            self.assertIsNone(store.preview(self.OWNER, self.ACCOUNT)["restore_pending"])


    def test_first_action_log_rejects_malformed_evidence_without_rotating(self):
        key="ig_v39_action_log"
        def event(n):
            return {"id":"fixture_"+str(n),"ts":n,"type":"verify","description":"Synthetic","mode":"main","data":{}}
        invalid=([event(1),event(1)],[event(1),event(2)],[event(0)],
                 [{**event(1),"id":" "}],[{**event(1),"ts":8640000000000001}],
                 [event(n) for n in range(501,0,-1)])
        for initial in (None, [], "absent"):
            with self.subTest(initial=initial), TemporaryDirectory() as tmp:
                store=wu.WorkspaceRecovery(Path(tmp))
                digest=None
                if initial is not None:
                    base=self.values()
                    if initial == []:
                        base={**base,key:"[]"}
                    digest=store.capture(self.OWNER,self.ACCOUNT,base,None)["digest"]
                for rows in invalid:
                    with self.assertRaisesRegex(ValueError,"rolling action history"):
                        store.capture(self.OWNER,self.ACCOUNT,{**self.values(),key:json.dumps(rows)},digest)
                    current=store.preview(self.OWNER,self.ACCOUNT)["generation"]
                    self.assertEqual(current["digest"] if current else None,digest)
                rows=[event(2),event(1)]
                saved=store.capture(self.OWNER,self.ACCOUNT,{**self.values(),key:json.dumps(rows)},digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],saved["digest"])

    def test_action_log_cannot_rotate_stale_modified_or_partial_history(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            key="ig_v39_action_log"
            def event(n):
                return {"id":"fixture_"+str(n),"ts":n,"type":"verify","description":"Synthetic decision","mode":"main","data":{"count":1}}
            def values(rows): return {**self.values(),key:json.dumps(rows)}
            initial=[event(n) for n in range(500,0,-1)]
            digest=store.capture(self.OWNER,self.ACCOUNT,values(initial),None)["digest"]
            bad=[initial[1:],initial[:-1],list(reversed(initial)),
                 [{**initial[0],"description":"changed"}]+initial[1:],
                 [initial[0],initial[0]]+initial[2:], [event(501)]+initial[:100],
                 [event(0)]+initial[:499]]
            for rows in bad:
                with self.subTest(length=len(rows),first=rows[0]),self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,values(rows),digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)
            rollover=[event(501)]+initial[:499]
            digest=store.capture(self.OWNER,self.ACCOUNT,values(rollover),digest)["digest"]
            whole=[event(n) for n in range(1001,501,-1)]
            receipt=store.capture(self.OWNER,self.ACCOUNT,values(whole),digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],receipt["digest"])
            # A not-yet-full log may grow normally, with ties permitted
            # when retained shared evidence proves the append.
            small=wu.WorkspaceRecovery(Path(tmp),"secondary")
            rows=[event(1)]
            digest=small.capture(self.OWNER,self.ACCOUNT,values(rows),None)["digest"]
            later=[{**event(2),"ts":1}]+rows
            self.assertNotEqual(small.capture(self.OWNER,self.ACCOUNT,values(later),digest)["digest"],digest)


    def test_snapshot_ingress_rejects_unrestorable_metadata_in_all_paths(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)/"app"
            store = wu.WorkspaceRecovery(root)
            key = wu.RECOVERY_SNAPSHOTS
            snapshot = {"id":"rel_fixture","savedAt":"2026-12-08T12:00:00Z",
                        "lastImportedAt":"2026-12-09T12:00:00Z","importCount":2,
                        "following":[["fixture_a",1]],"followers":[],"pending":[]}
            valid = {**self.values(),key:json.dumps([snapshot])}
            doc = store.export_live(self.OWNER,self.ACCOUNT,valid)["generation"]
            self.assertEqual(store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(doc))["generation"],doc)
            bad = [
                {"savedAt":"20261208"}, {"savedAt":"2026-12-08T12:00:00"},
                {"lastImportedAt":"not-a-date"}, {"lastImportedAt":"2026-12-09T12:00:00+01:60"},
                {"lastImportedAt":"2026-12-07T12:00:00Z"}, {"lastImportedAt":None},
                {"importCount":True}, {"importCount":0}, {"importCount":1.5},
                {"importCount":9007199254740992}, {"following":[["fixture_a",-1]]},
                {"pending":[["fixture_a",8640000000000001]]},
                {"counts":None}, {"counts":{"following":"1"}},
                {"counts":{"following":True}}, {"counts":{"followers":1}},
                {"listCoverage":None}, {"listCoverage":{"following":True}},
                {"listCoverage":{"following":1,"followers":False,"pending":False}},
                {"listCoverage":{"following":True,"followers":True,"pending":False}},
            ]
            for change in bad:
                values = {**valid,key:json.dumps([{**snapshot,**change}])}
                forged = {**doc,"values":values}
                forged["digest"] = hashlib.sha256(wu._recovery_bytes({k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                with self.subTest(change=change):
                    with self.assertRaises(ValueError):
                        store.capture(self.OWNER,self.ACCOUNT,values,None)
                    with self.assertRaises(ValueError):
                        store.export_live(self.OWNER,self.ACCOUNT,values)
                    with self.assertRaises(ValueError):
                        store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                    self.assertFalse(root.exists())
            digest = store.capture(self.OWNER,self.ACCOUNT,valid,None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            before = {p.name:p.read_bytes() for p in store._generations(scope)}
            for change in bad:
                with self.subTest(rotation=change), self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,{**valid,key:json.dumps([{**snapshot,**change}])},digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},before)
            next_row = {**snapshot,"lastImportedAt":"2026-12-09T14:00:00+01:00","importCount":3,
                        "counts":{"following":1,"followers":0,"pending":0}}
            receipt = store.capture(self.OWNER,self.ACCOUNT,{**valid,key:json.dumps([next_row])},digest)
            self.assertNotEqual(receipt["digest"],digest)

    def test_snapshot_legacy_metadata_does_not_block_unrelated_recovery(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            key = wu.RECOVERY_SNAPSHOTS
            snapshot = {"id":"rel_fixture","savedAt":"2026-12-08T12:00:00Z",
                        "lastImportedAt":"not-a-date","importCount":True,
                        "following":[["fixture_a",1]],"followers":[],"pending":[]}
            values = {**self.values(),key:json.dumps([snapshot])}
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            doc = {"schema":1,"scope":scope,"created":"20261212000000000000","values":values}
            digest = hashlib.sha256(wu._recovery_bytes(doc)).hexdigest()
            doc["digest"] = digest
            path = store._directory(scope,create=True)/f"generation-{doc['created']}-{digest}.json"
            path.write_bytes(wu._recovery_bytes(doc))
            original = path.read_bytes()
            self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,digest)["generation"],doc)
            with self.assertRaises(ValueError):
                store.export_live(self.OWNER,self.ACCOUNT,values)
            updated = {**self.values(2),key:values[key]}
            receipt = store.capture(self.OWNER,self.ACCOUNT,updated,digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],receipt["digest"])
            self.assertEqual(path.read_bytes(),original)

    def test_snapshot_rotation_preserves_original_date_and_reimport_progress(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            key=wu.RECOVERY_SNAPSHOTS
            snapshot={"id":"rel_fixture","savedAt":"2026-12-08T12:00:00Z",
                      "lastImportedAt":"2026-12-09T12:00:00Z","importCount":3,
                      "following":[["fixture_a",1]],"followers":[],"pending":[]}
            def values(row): return {**self.values(),key:json.dumps([row])}
            digest=store.capture(self.OWNER,self.ACCOUNT,values(snapshot),None)["digest"]
            for stale in ({**snapshot,"savedAt":"2026-12-09T12:00:00Z"},
                          {**snapshot,"lastImportedAt":"2026-12-08T12:00:00Z"},
                          {**snapshot,"importCount":2},
                          {**snapshot,"followersEvidence":"complete_or_json"},
                          {**snapshot,"listCoverage":{"following":True,"followers":False,"pending":False}}):
                with self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,values(stale),digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)
            later={**snapshot,"importCount":4,"lastImportedAt":"2026-12-09T13:00:00Z","source":"manual"}
            updated=store.capture(self.OWNER,self.ACCOUNT,values(later),digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],updated["digest"])
            # A new observation with different coverage has a separate identity.
            observed={**later,"id":"rel_fixturecollision1","followersEvidence":"html_partial",
                      "listCoverage":{"following":True,"followers":False,"pending":False}}
            next_generation=store.capture(self.OWNER,self.ACCOUNT,{**self.values(),key:json.dumps([later,observed])},updated["digest"])
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],next_generation["digest"])

    def test_audit_receipt_rejects_same_id_different_content_and_ignores_order(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            key=wu.RECOVERY_AUDIT
            rows=[{"id":"one","action":"reviewed","ts":1,"decision":"keep"},
                  {"id":"two","action":"opened","ts":2}]
            digest=store.capture(self.OWNER,self.ACCOUNT,{**self.values(),key:json.dumps(rows)},None)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest)
            for proof in (None,{key:[{**rows[0],"decision":"different"},rows[1]]},
                          {key:[rows[0],rows[0]]},{key:[rows[0]]}):
                with self.assertRaises(ValueError):
                    self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),["one","two"],
                                         durable_readback=proof)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
            self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),["one","two"],
                                 durable_readback={key:list(reversed(rows))})
            self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])

    def test_history_codec_rotation_uses_actual_profiles_not_envelope_keys(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            key = "ig_v69_profile_history"
            def packed(users, version):
                if version == 1:
                    return {u: {"reviewed": 1, "events": [{"ts": 1, "event": "review", "details": {}}]} for u in users}
                rows = [[u, (1 << 3) | (1 << 10), None, None, None, 1,
                         None, None, None, None, None, None,
                         [[0, 1, 0]] if version == 3 else [[0, 1, "review", {}]], {}] for u in users]
                value = {"__igcHistoryCompact": version, "rows": rows}
                if version == 3:
                    value["dictionary"] = [["review", {}]]
                return value
            full = {**self.values(), key: json.dumps(packed(["fixture_a", "fixture_b"], 3))}
            digest = store.capture(self.OWNER, self.ACCOUNT, full, None)["digest"]
            for codec in (1, 2, 3):
                reduced = {**full, key: json.dumps(packed(["fixture_a"], codec))}
                with self.subTest(codec=codec), self.assertRaisesRegex(ValueError, "would remove saved"):
                    store.capture(self.OWNER, self.ACCOUNT, reduced, digest)
            for malformed in (packed(["fixture_a","FIXTURE_A"],3),
                              {"__igcHistoryCompact": 4, "rows": []},
                              {**packed(["fixture_a"],3), "dictionary": []}):
                with self.subTest(malformed=malformed), self.assertRaises(ValueError):
                    store.capture(self.OWNER, self.ACCOUNT, {**full,key:json.dumps(malformed)}, digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"], digest)
            # A valid lossless migration across all three codecs is allowed.
            for codec in (2,1,3):
                values = {**full,key:json.dumps(packed(["fixture_a","fixture_b"],codec))}
                digest = store.capture(self.OWNER,self.ACCOUNT,values,digest)["digest"]
                self.assertEqual(set(wu._history_records(json.loads(values[key]))), {"fixture_a","fixture_b"})


    def test_same_identity_stale_review_metadata_cannot_rotate_recovery(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            pending = "ig_v50_pending_review_meta"
            first = {**self.values(), self.REVIEW: '{"fixture_1":{"reviewedAt":100,"relation":"friend"}}',
                     pending: '{"fixture_1":{"reviewedAt":200,"decision":"reviewed"}}'}
            digest = store.capture(self.OWNER, self.ACCOUNT, first, None)["digest"]
            for key, raw in ((self.REVIEW, '{"fixture_1":{"reviewedAt":99}}'),
                             (self.REVIEW, '{"fixture_1":{"reviewedAt":100,"relation":"unknown"}}'),
                             (pending, '{"fixture_1":{"reviewedAt":199}}'),
                             (pending, '{"fixture_1":{}}')):
                with self.subTest(key=key, raw=raw), self.assertRaises(ValueError):
                    store.capture(self.OWNER, self.ACCOUNT, {**first, key:raw}, digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"], digest)
            later = {**first, self.REVIEW: '{"fixture_1":{"reviewedAt":101,"relation":"unknown"}}'}
            receipt = store.capture(self.OWNER,self.ACCOUNT,later,digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],receipt["digest"])

    def test_pending_double_check_archive_rotation_preserves_exact_review_evidence(self):
        key = "ig_v50_pending_review_meta"

        def event(n):
            return {"reviewedAt":n,"decision":"still_pending","label":"Pending Double Check","riskScore":1}

        def values(now, history):
            return {**self.values(), key:json.dumps({"fixture_1":{
                **event(now),"previousReviews":history}})}

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = wu.WorkspaceRecovery(root)
            other = store.capture(self.OWNER,"ig_fixture_b",self.values(),None)["digest"]
            old = [event(n) for n in range(1,25)]
            digest = store.capture(self.OWNER,self.ACCOUNT,values(25,old),None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            paths = {p.name:p.read_bytes() for p in store._generations(scope)}
            bad = [[], old[1:], [{**old[0],"decision":"cancelled"}]+old[1:],
                   list(reversed(old)), old+[event(27)], old+[{"reviewedAt":0}],
                   old+[event(25),event(26)]]
            # Newer current decision is insufficient to overwrite old archive.
            for history in bad:
                with self.subTest(history=history), self.assertRaisesRegex(ValueError,"Pending review history"):
                    store.capture(self.OWNER,self.ACCOUNT,values(26,history),digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},paths)
            # Normal review keeps the archive; Double Check adds one exact event.
            digest = store.capture(self.OWNER,self.ACCOUNT,values(26,old),digest)["digest"]
            full = old+[event(26)]
            digest = store.capture(self.OWNER,self.ACCOUNT,values(27,full),digest)["digest"]
            # Restart and roll the bounded archive, with exact retained overlap.
            store = wu.WorkspaceRecovery(root)
            rolled = full[1:]+[event(27)]
            digest = store.capture(self.OWNER,self.ACCOUNT,values(28,rolled),digest)["digest"]
            changed = [{**row,"label":"rewritten"} for row in rolled]
            with self.assertRaisesRegex(ValueError,"Pending review history"):
                store.capture(self.OWNER,self.ACCOUNT,values(29,changed),digest)
            # A wholly newer full window is legitimate; a partial newer one is not.
            newer = [event(n) for n in range(29,54)]
            with self.assertRaisesRegex(ValueError,"Pending review history"):
                store.capture(self.OWNER,self.ACCOUNT,values(54,newer[:-1]),digest)
            digest = store.capture(self.OWNER,self.ACCOUNT,values(54,newer),digest)["digest"]
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)
            self.assertEqual(store.preview(self.OWNER,"ig_fixture_b")["generation"]["digest"],other)

    def test_pending_snapshot_ingress_rejects_ambiguous_or_invalid_records(self):
        key="ig_v47_pending_requests"
        with TemporaryDirectory() as tmp:
            root=Path(tmp)/"app"
            store=wu.WorkspaceRecovery(root)
            valid={**self.values(),key:'[{"username":"first","timestamp":0},{"username":"second","timestamp":12}]'}
            doc=store.export_live(self.OWNER,self.ACCOUNT,valid)["generation"]
            self.assertEqual(store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(doc))["generation"],doc)
            bad=[
                [{"username":"first"},{"username":"FIRST"}],
                [{"username":"first"},{"username":"first"}],
                [{"username":"invalid user"}], [{"name":"display name"}],
                [["first",1]], [None], [{"username":"first","timestamp":True}],
                [{"username":"first","timestamp":"1"}], [{"username":"first","timestamp":-1}],
            ]
            for rows in bad:
                values={**valid,key:json.dumps(rows)}
                forged={**doc,"values":values}
                forged["digest"]=hashlib.sha256(wu._recovery_bytes({k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                with self.subTest(rows=rows):
                    with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                        store.capture(self.OWNER,self.ACCOUNT,values,None)
                    with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                        store.export_live(self.OWNER,self.ACCOUNT,values)
                    with self.assertRaisesRegex(ValueError,"Recovery import failed"):
                        store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                    self.assertFalse(root.exists())
            digest=store.capture(self.OWNER,self.ACCOUNT,valid,None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            before={p.name:p.read_bytes() for p in store._generations(scope)}
            for rows in bad:
                with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                    store.capture(self.OWNER,self.ACCOUNT,{**valid,key:json.dumps(rows)},digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},before)
            updated={**valid,key:'[{"username":"third","timestamp":13}]'}
            new=store.capture(self.OWNER,self.ACCOUNT,updated,digest)["digest"]
            self.assertNotEqual(new,digest)
            self.assertEqual(wu.WorkspaceRecovery(root).preview(self.OWNER,self.ACCOUNT)["generation"]["values"],updated)

    def test_full_restore_requires_exact_ordinary_receipt_and_preserves_intent(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            values = self.values()
            digest = store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest)
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals = {p.name:p.read_bytes() for p in store._generations(scope)}
            for extra in ({"ig_v43_snooze_map":"{}"}, {"ig_v13_done":'["foreign"]'},
                          {"unrecognized":"{}"}, {wu.RECOVERY_FOCUS:"{}"}):
                with self.subTest(extra=extra), self.assertRaisesRegex(ValueError,"readback incomplete"):
                    self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,{**values,**extra},[])
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
            self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,values,[])
            self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])
            self.assertEqual(originals,{p.name:p.read_bytes() for p in store._generations(scope)})

    def test_new_recovery_review_and_pause_records_must_be_structurally_valid(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)/"app"
            store = wu.WorkspaceRecovery(root)
            good = self.values()
            doc = store.export_live(self.OWNER,self.ACCOUNT,good)["generation"]
            cases = []
            for key in ("ig_v15_review_meta","ig_v50_pending_review_meta"):
                for record in (None, True, 1, [], {"reviewedAt":True}, {"reviewedAt":"1"},
                               {"reviewedAt":0}, {"reviewedAt":-1}, {"reviewedAt":8640000000000001}):
                    cases.append((key,record))
            for key in ("ig_v43_snooze_map","ig_v50_pending_snooze_map"):
                for record in (None, True, "1", [], {}, -1, 8640000000000001):
                    cases.append((key,record))
            for key,record in cases:
                values={**good,key:json.dumps({"fixture_1":record})}
                forged={**doc,"values":values}
                forged["digest"]=hashlib.sha256(wu._recovery_bytes(
                    {k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                with self.subTest(key=key,record=record):
                    with self.assertRaisesRegex(ValueError,"Invalid recovery"):
                        store.capture(self.OWNER,self.ACCOUNT,values,None)
                    with self.assertRaisesRegex(ValueError,"Invalid recovery"):
                        store.export_live(self.OWNER,self.ACCOUNT,values)
                    with self.assertRaisesRegex(ValueError,"Recovery import failed"):
                        store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                    self.assertFalse(root.exists())
            digest=store.capture(self.OWNER,self.ACCOUNT,good,None)["digest"]
            scope=wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals={p.name:p.read_bytes() for p in store._generations(scope)}
            for key,record in cases:
                with self.subTest(key=key,record=record), self.assertRaisesRegex(ValueError,"Invalid recovery"):
                    store.capture(self.OWNER,self.ACCOUNT,{**good,key:json.dumps({"fixture_1":record})},digest)
                self.assertEqual(originals,{p.name:p.read_bytes() for p in store._generations(scope)})
            later={**good,"ig_v50_pending_review_meta":'{"fixture_1":{"reviewedAt":3}}',
                   "ig_v43_snooze_map":'{"fixture_1":4}'}
            next_digest=store.capture(self.OWNER,self.ACCOUNT,later,digest)["digest"]
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],next_digest)

    def test_legacy_equality_cannot_hide_invalid_boolean_replacement(self):
        with TemporaryDirectory() as tmp:
            store=wu.WorkspaceRecovery(Path(tmp))
            good={**self.values(),"ig_v43_snooze_map":'{"fixture_1":1}',
                  "ig_v47_pending_requests":'[{"username":"fixture_1","timestamp":1}]'}
            digest=store.capture(self.OWNER,self.ACCOUNT,good,None)["digest"]
            for key,raw in (("ig_v43_snooze_map",'{"fixture_1":true}'),
                            ("ig_v47_pending_requests",'[{"username":"fixture_1","timestamp":true}]'),
                            (self.REVIEW,'{"fixture_1":{"reviewedAt":true}}')):
                with self.subTest(key=key),self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,{**good,key:raw},digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)

    def test_recovery_ingress_reuses_identity_rules_for_capture_and_portable_files(self):
        # The comparison engine already rejects ambiguous identities. A
        # valid outer checksum must not turn them into restorable evidence.
        with TemporaryDirectory() as tmp:
            root = Path(tmp)/"app"
            store = wu.WorkspaceRecovery(root)
            valid = self.values()
            doc = store.export_live(self.OWNER,self.ACCOUNT,valid)["generation"]
            self.assertEqual(store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(doc))["generation"],doc)
            bad = []
            for key in wu._COMPARISON_PROFILE_SETS:
                bad.extend((key, json.dumps(rows)) for rows in (
                    ["fixture_1","FIXTURE_1"], ["fixture_1","fixture_1"], [None],
                    ["invalid user"], ["x"*31], [""]))
            for key in wu._COMPARISON_PROFILE_MAPS:
                bad.extend((key,json.dumps(rows)) for rows in (
                    {"fixture_1":1,"FIXTURE_1":2}, {"invalid user":1}, {"":1}))
            for key, raw in bad:
                values = {**valid,key:raw}
                forged = {**doc,"values":values}
                forged["digest"] = hashlib.sha256(wu._recovery_bytes(
                    {k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                with self.subTest(key=key, raw=raw):
                    with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                        store.capture(self.OWNER,self.ACCOUNT,values,None)
                    with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                        store.export_live(self.OWNER,self.ACCOUNT,values)
                    with self.assertRaisesRegex(ValueError,"Recovery import failed"):
                        store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                    self.assertFalse(root.exists())
            digest = store.capture(self.OWNER,self.ACCOUNT,valid,None)["digest"]
            other = store.capture(self.OWNER,"ig_fixture_b",valid,None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals = {p.name:p.read_bytes() for p in store._generations(scope)}
            for key, raw in bad:
                with self.subTest(key=key,raw=raw), self.assertRaisesRegex(ValueError,"recovery profile identity"):
                    store.capture(self.OWNER,self.ACCOUNT,{**valid,key:raw},digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},originals)
            # Case is preserved, not normalized or silently merged.
            expanded = {**valid,"ig_v13_done":'["Mixed.Case"]'}
            next_digest = store.capture(self.OWNER,self.ACCOUNT,expanded,digest)["digest"]
            reopened = wu.WorkspaceRecovery(root)
            self.assertEqual(reopened.preview(self.OWNER,self.ACCOUNT)["generation"]["values"],expanded)
            self.assertEqual(reopened.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],next_digest)
            self.assertEqual(reopened.preview(self.OWNER,"ig_fixture_b")["generation"]["digest"],other)

    def test_ambiguous_legacy_identity_remains_readable_without_silent_rewrite(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = wu.WorkspaceRecovery(root)
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            old = {**self.values(),self.PROTECTED:'["fixture_1","FIXTURE_1"]'}
            doc = {"schema":1,"scope":scope,"created":"20260101000000000000","values":old}
            doc["digest"] = hashlib.sha256(wu._recovery_bytes(doc)).hexdigest()
            folder = store._directory(scope,create=True)
            target = folder/("generation-"+doc["created"]+"-"+doc["digest"]+".json")
            target.write_bytes(wu._recovery_bytes(doc))
            original = target.read_bytes()
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"],doc)
            self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,doc["digest"])["generation"],doc)
            result = store.compare_live(self.OWNER,self.ACCOUNT,old,doc["digest"])
            self.assertEqual(next(row for row in result["rows"] if row["ledger"]==self.PROTECTED)["mode"],"unrecognized")
            # A changed ambiguous ledger must not rotate the recovery.
            invalid = {**old,self.PROTECTED:'["fixture_1","FIXTURE_1","bad user"]'}
            with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                store.capture(self.OWNER,self.ACCOUNT,invalid,doc["digest"])
            self.assertEqual(target.read_bytes(),original)
            # An unrelated valid ledger can advance without rewriting the
            # old ambiguous bytes. A verified portable export is stricter.
            updated = {**old,"ig_v13_done":'["new.review"]'}
            receipt = store.capture(self.OWNER,self.ACCOUNT,updated,doc["digest"])
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["values"],updated)
            self.assertEqual(target.read_bytes(),original)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],receipt["digest"])
            with self.assertRaisesRegex(ValueError,"recovery profile identity"):
                store.export_live(self.OWNER,self.ACCOUNT,updated)

    def test_pending_archive_first_capture_and_portable_roundtrip_validate_structure(self):
        key = "ig_v50_pending_review_meta"
        def event(n):
            return {"reviewedAt":n, "decision":"still_pending"}
        def values(entry):
            return {**self.values(), key:json.dumps({"fixture_1":entry})}
        good = {"reviewedAt":30, "previousReviews":[event(1),event(2),event(2)]}
        invalid = [
            {**good,"previousReviews":{}},
            {**good,"previousReviews":[None]},
            {**good,"previousReviews":[event(True)]},
            {**good,"previousReviews":[event(0)]},
            {**good,"previousReviews":[event(31)]},
            {**good,"previousReviews":[event(2),event(1)]},
            {**good,"previousReviews":[event(n) for n in range(1,27)]},
            {**good,"reviewedAt":None},
            {**good,"reviewedAt":8640000000000001},
        ]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)/"app"
            store = wu.WorkspaceRecovery(root)
            valid = values(good)
            doc = store.export_live(self.OWNER,self.ACCOUNT,valid)["generation"]
            self.assertEqual(store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(doc))["generation"],doc)
            for entry in invalid:
                bad = values(entry)
                forged = {**doc,"values":bad}
                forged["digest"] = hashlib.sha256(wu._recovery_bytes(
                    {k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                with self.subTest(entry=entry):
                    with self.assertRaisesRegex(ValueError,"Pending review history"):
                        store.capture(self.OWNER,self.ACCOUNT,bad,None)
                    with self.assertRaisesRegex(ValueError,"Pending review history"):
                        store.export_live(self.OWNER,self.ACCOUNT,bad)
                    with self.assertRaisesRegex(ValueError,"Recovery import failed"):
                        store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                    self.assertFalse(root.exists())
            digest = store.capture(self.OWNER,self.ACCOUNT,valid,None)["digest"]
            other = store.capture(self.OWNER,"ig_fixture_b",valid,None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            original = {p.name:p.read_bytes() for p in store._generations(scope)}
            for entry in invalid:
                bad = {**valid,key:json.dumps({"fixture_1":good,"new_fixture":entry})}
                with self.assertRaisesRegex(ValueError,"Pending review history"):
                    store.capture(self.OWNER,self.ACCOUNT,bad,digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},original)
            updated = {**valid,key:json.dumps({"fixture_1":good,"new_fixture":
                        {"reviewedAt":31,"previousReviews":[event(30)]}})}
            saved = store.capture(self.OWNER,self.ACCOUNT,updated,digest)["digest"]
            reopened = wu.WorkspaceRecovery(root)
            self.assertEqual(reopened.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],saved)
            self.assertEqual(reopened.preview(self.OWNER,"ig_fixture_b")["generation"]["digest"],other)

    def test_pending_archive_legacy_generation_readable_but_not_silently_rewritten(self):
        key = "ig_v50_pending_review_meta"
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = wu.WorkspaceRecovery(root)
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            old = {**self.values(),key:json.dumps({"fixture_1":{
                "reviewedAt":5,"previousReviews":[{"reviewedAt":9}]}})}
            doc = {"schema":1,"scope":scope,"created":"20260101000000000000","values":old}
            doc["digest"] = hashlib.sha256(wu._recovery_bytes(doc)).hexdigest()
            folder = store._directory(scope,create=True)
            path = folder / ("generation-"+doc["created"]+"-"+doc["digest"]+".json")
            path.write_bytes(wu._recovery_bytes(doc))
            original = path.read_bytes()
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"],doc)
            self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,doc["digest"])["generation"],doc)
            changed = {**old,key:json.dumps({"fixture_1":{
                "reviewedAt":6,"previousReviews":[{"reviewedAt":9}]}})}
            with self.assertRaisesRegex(ValueError,"Pending review history"):
                store.capture(self.OWNER,self.ACCOUNT,changed,doc["digest"])
            self.assertEqual(path.read_bytes(),original)
            updated = {**old,self.PROTECTED:json.dumps(["fixture_1","new_fixture"])}
            saved = store.capture(self.OWNER,self.ACCOUNT,updated,doc["digest"])["digest"]
            self.assertEqual(path.read_bytes(),original)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],saved)

    def test_portable_action_log_validation_matches_first_capture_without_mutation(self):
        key = "ig_v39_action_log"

        def event(n):
            return {"id":"portable_"+str(n),"ts":n,"type":"verify","description":"fixture","mode":"main","data":{}}

        with TemporaryDirectory() as tmp:
            root = Path(tmp)/"app"
            store = wu.WorkspaceRecovery(root)
            valid = {**self.values(),key:json.dumps([event(2),event(1)])}
            doc = store.export_live(self.OWNER,self.ACCOUNT,valid)["generation"]
            self.assertEqual(store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(doc))["generation"],doc)
            self.assertFalse(root.exists())
            for rows in ([event(1),event(1)],[event(1),event(2)],[event(0)],
                         [{**event(1),"id":" "}],[event(n) for n in range(501,0,-1)]):
                values = {**valid,key:json.dumps(rows)}
                # A self-consistent checksum cannot turn invalid records into
                # valid evidence. Export and inspect must both fail closed.
                forged = {**doc,"values":values}
                forged["digest"] = hashlib.sha256(wu._recovery_bytes(
                    {k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                with self.subTest(rows=len(rows)), self.assertRaisesRegex(ValueError,"rolling action history"):
                    store.export_live(self.OWNER,self.ACCOUNT,values)
                with self.assertRaisesRegex(ValueError,"Recovery import failed"):
                    store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                self.assertFalse(root.exists())
            digest = store.capture(self.OWNER,self.ACCOUNT,valid,None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals = {p.name:p.read_bytes() for p in store._generations(scope)}
            with self.assertRaises(ValueError):
                store.export_live(self.OWNER,self.ACCOUNT,{**valid,key:json.dumps([event(1),event(1)])})
            self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},originals)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)

    def test_profile_history_ingress_validates_decoded_records_for_all_codecs(self):
        key = "ig_v69_profile_history"
        def packed(entry, codec):
            if codec == 1:
                return {"fixture_1": entry}
            # The generic legacy row tag carries opaque values in either
            # codec. Exercise normal masks and dictionary-backed events too.
            if not isinstance(entry, dict):
                rows = [["fixture_1", -1, entry]]
            else:
                mask = 0
                fields = []
                for i, field in enumerate(wu.HISTORY_FIELDS):
                    value = entry.get(field)
                    if field in entry:
                        mask |= 1 << i
                    if field == "events" and isinstance(value, list):
                        value = [[1, event] for event in value]
                    fields.append(value)
                rows = [["fixture_1", mask, *fields, {}]]
            doc = {"__igcHistoryCompact": codec, "rows": rows}
            if codec == 3:
                doc["dictionary"] = []
            return doc

        good_entry = {"username":"fixture_1", "reviewed":1, "opened":0,
                      "lastReviewed":1, "lastDecision":"keep",
                      "events":[{"ts":1,"event":"review","details":{"decision":"keep"}}]}
        bad_entries = [None, True, [], 1, {"username":"fixture_b"},
                       {"reviewed":True}, {"opened":-1}, {"reopened":1.5},
                       {"unconfirmed":"2"}, {"snoozed":9007199254740992},
                       {"lastOpened":True}, {"lastReviewed":8640000000000001},
                       {"lastDecision":[]}, {"lastSection":False}, {"events":{}},
                       {"events":[None]}, {"events":[{"ts":True,"event":"review"}]},
                       {"events":[{"ts":1,"event":""}]},
                       {"events":[{"ts":1,"event":"review","details":[]}]}]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)/"app"
            store = wu.WorkspaceRecovery(root)
            valid = {**self.values(),key:json.dumps(packed(good_entry, 1))}
            doc = store.export_live(self.OWNER,self.ACCOUNT,valid)["generation"]
            for codec in (1, 2, 3):
                for entry in bad_entries:
                    values = {**valid,key:json.dumps(packed(entry,codec))}
                    forged = {**doc,"values":values}
                    forged["digest"] = hashlib.sha256(wu._recovery_bytes(
                        {k:v for k,v in forged.items() if k!="digest"})).hexdigest()
                    with self.subTest(codec=codec,entry=entry):
                        with self.assertRaisesRegex(ValueError,"Invalid recovery profile history"):
                            store.capture(self.OWNER,self.ACCOUNT,values,None)
                        with self.assertRaisesRegex(ValueError,"Invalid recovery profile history"):
                            store.export_live(self.OWNER,self.ACCOUNT,values)
                        with self.assertRaisesRegex(ValueError,"Recovery import failed"):
                            store.inspect_import(self.OWNER,self.ACCOUNT,json.dumps(forged))
                        self.assertFalse(root.exists())
            digest = store.capture(self.OWNER,self.ACCOUNT,valid,None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals = {p.name:p.read_bytes() for p in store._generations(scope)}
            for entry in bad_entries:
                with self.subTest(changed=entry),self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,{**valid,key:json.dumps(packed(entry,3))},digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},originals)
            for codec in (2,3,1):
                values = {**valid,key:json.dumps(packed(good_entry,codec))}
                digest = store.capture(self.OWNER,self.ACCOUNT,values,digest)["digest"]
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["values"],values)
            # New decoded dictionary events use the same validation.
            fields = [None]*len(wu.HISTORY_FIELDS)
            fields[-1] = [[0, True, 0]]
            dictionary = {"__igcHistoryCompact":3,"dictionary":[["review",{}]],
                          "rows":[["fixture_1",1<<10,*fields,{}]]}
            with self.assertRaisesRegex(ValueError,"Invalid recovery profile history"):
                store.export_live(self.OWNER,self.ACCOUNT,{**valid,key:json.dumps(dictionary)})

    def test_profile_history_legacy_generation_preserved_but_not_newly_admitted(self):
        key = "ig_v69_profile_history"
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            values = {**self.values(),key:'{"fixture_1":true}'}
            # Simulate a generation admitted by the previous permissive reader.
            doc = {"schema":1,"scope":scope,"created":"20261212000000000000","values":values}
            digest = hashlib.sha256(wu._recovery_bytes(doc)).hexdigest()
            doc["digest"] = digest
            directory = store._directory(scope,create=True)
            path = directory/f"generation-{doc['created']}-{digest}.json"
            path.write_bytes(wu._recovery_bytes(doc))
            original = path.read_bytes()
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"],doc)
            self.assertEqual(store.export_generation(self.OWNER,self.ACCOUNT,digest)["generation"],doc)
            with self.assertRaises(ValueError):
                store.export_live(self.OWNER,self.ACCOUNT,values)
            with self.assertRaises(ValueError):
                store.capture(self.OWNER,self.ACCOUNT,{**values,key:'{"fixture_1":1}'},digest)
            self.assertEqual(path.read_bytes(),original)
            updated = {**self.values(2),key:values[key]}
            receipt = store.capture(self.OWNER,self.ACCOUNT,updated,digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],receipt["digest"])
            self.assertEqual(path.read_bytes(),original)

    def test_json_types_cannot_bypass_recovery_evidence_immutability(self):
        key = "ig_v69_profile_history"
        def encoded(value):
            return json.dumps(value,separators=(",",":"))
        history = {"fixture_1":{"reviewed":1,"events":[{"ts":1,"event":"review","details":{"flag":1}}]}}
        action = [{"id":"fixture_action","ts":1,"type":"verify","data":{"flag":1}}]
        review = {"fixture_1":{"reviewedAt":1,"flag":1}}
        pending = {"fixture_1":{"reviewedAt":2,"previousReviews":[{"reviewedAt":1,"flag":1}]}}
        snapshot = [{"id":"rel_fixture","savedAt":"2026-12-08T12:00:00Z","following":[],
                     "followers":[],"pending":[],"followersEvidence":{"flag":1}}]
        cases = [(key,history),("ig_v39_action_log",action),
                 (self.REVIEW,review),("ig_v50_pending_review_meta",pending),
                 (wu.RECOVERY_SNAPSHOTS,snapshot)]
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            values = {**self.values(),**{k:encoded(v) for k,v in cases}}
            digest = store.capture(self.OWNER,self.ACCOUNT,values,None)["digest"]
            scope = wu._recovery_scope(self.OWNER,self.ACCOUNT)
            originals = {p.name:p.read_bytes() for p in store._generations(scope)}
            for k,v in cases:
                changed = encoded(v).replace('"flag":1','"flag":true')
                self.assertNotEqual(changed,encoded(v))
                with self.subTest(key=k),self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,{**values,k:changed},digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)
                self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},originals)
            # A boolean timestamp also previously bypassed action admission.
            changed = encoded(action).replace('"ts":1','"ts":true')
            with self.assertRaises(ValueError):
                store.capture(self.OWNER,self.ACCOUNT,{**values,"ig_v39_action_log":changed},digest)
            self.assertEqual({p.name:p.read_bytes() for p in store._generations(scope)},originals)

    def test_history_same_identity_preserves_counters_dates_and_rolling_events(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            key = "ig_v69_profile_history"
            events = [{"ts":i,"event":"review","details":{"decision":"keep"}} for i in range(1,26)]
            initial = {"reviewed":25,"lastReviewed":25,"lastDecision":"keep","events":events}
            def values(entry):
                return {**self.values(),key:json.dumps({"fixture_1":entry})}
            digest = store.capture(self.OWNER,self.ACCOUNT,values(initial),None)["digest"]
            changed = [dict(events[0],event="open")] + events[1:]
            for stale in ({**initial,"reviewed":24}, {**initial,"lastReviewed":24},
                          {**initial,"lastDecision":"different"},
                          {**initial,"events":events[1:]}, {**initial,"events":changed},
                          {**initial,"events":events[::-1]}, {**initial,"events":[]}):
                with self.subTest(stale=stale), self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,values(stale),digest)
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)
            new_event = {"ts":26,"event":"review","details":{"decision":"keep"}}
            rolled = {**initial,"reviewed":26,"lastReviewed":26,"events":events[1:]+[new_event]}
            digest = store.capture(self.OWNER,self.ACCOUNT,values(rolled),digest)["digest"]
            newer = {**rolled,"reviewed":51,"lastReviewed":51,
                     "events":[{**new_event,"ts":i} for i in range(27,52)]}
            digest = store.capture(self.OWNER,self.ACCOUNT,values(newer),digest)["digest"]
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)


    def test_profile_counts_recovery_preserves_dated_evidence_and_latest(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            k = wu.RECOVERY_COUNTS
            row = {"username":"fixture_a","followers":"42","following":"3",
                   "checked_at":"2026-12-09T12:00:00Z","status":"ok",
                   "source":"fixture","approximate":False}
            first = {**self.values(),k:json.dumps({"latest":[row],"history":[row]})}
            for mismatched in ({**row,"source":"different"},{**row,"approximate":True}):
                with self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,{**first,k:json.dumps({"latest":[mismatched],"history":[row]})},None)
            digest = store.capture(self.OWNER,self.ACCOUNT,first,None)["digest"]
            later = {**row,"followers":"43","checked_at":"2026-12-09T13:00:00Z"}
            for latest, history in [([later],[later]), ([],[row]), ([row],[{**row,"source":"changed"}]),
                                    ([{**row,"status":"error"}],[row]),([row],[row,row])]:
                with self.subTest(latest=latest,history=history), self.assertRaises(ValueError):
                    store.capture(self.OWNER,self.ACCOUNT,{**first,k:json.dumps({"latest":latest,"history":history})},digest)
            second={**first,k:json.dumps({"latest":[later],"history":[row,later]})}
            digest=store.capture(self.OWNER,self.ACCOUNT,second,digest)["digest"]
            self._observed(store,"begin_restore",self.OWNER,self.ACCOUNT,digest)
            with self.assertRaises(ValueError):
                self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],[],{"latest":["fixture_a"],"history":[]})
            receipt={"latest":["fixture_a"],"history":[[r["username"],r["checked_at"],r["followers"],r["following"]] for r in (row,later)]}
            with self.assertRaisesRegex(ValueError,"Durable recovery readback"):
                self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],[],receipt)
            inconsistent={"latest":[{**later,"source":"changed"}],"history":[row,later]}
            with self.assertRaisesRegex(ValueError,"matching historical evidence and provenance"):
                self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],[],receipt,
                                     durable_readback={k:inconsistent})
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
            changed={**later,"source":"changed"}
            for incorrect in [{"latest":[changed],"history":[row,changed]},
                              {"latest":[later],"history":[{**row,"approximate":True},later]}]:
                with self.assertRaisesRegex(ValueError,"readback differs"):
                    self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],[],receipt,
                                         durable_readback={k:incorrect})
                self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"],digest)
            self._observed(store,"finish_restore",self.OWNER,self.ACCOUNT,digest,self.values(),[],[],receipt,
                                 durable_readback={k:{"latest":[later],"history":[row,later]}})
            self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["restore_pending"])


    def test_profile_counts_native_timestamp_matches_browser_contract(self):
        base = {"username":"fixture_a","followers":"42","following":"3",
                "status":"ok","source":"fixture","approximate":False}
        for stamp in ("2026-12-09T12:00:00.1234567Z",
                      "2026-12-09T12:00:00,1Z",
                      "2026-12-09T12:00:00+00:00:01",
                      "2026-12-09T12:00:00+01:60",
                      "2026-12-09T12:00:00+24:00",
                      "2026-02-29T12:00:00Z",
                      "2026-12-09T12:00:00"):
            with self.subTest(stamp=stamp), self.assertRaisesRegex(ValueError,"timestamp"):
                row = {**base,"checked_at":stamp}
                wu._counts_records({"latest":[row],"history":[row]})
        for stamp in ("2026-12-09T12:00Z",
                      "2026-12-09T12:00:00.123456Z",
                      "2024-02-29T12:00:00-06:00",
                      "2026-12-09T12:00:00+05:30"):
            with self.subTest(stamp=stamp):
                row = {**base,"checked_at":stamp}
                latest, history = wu._counts_records({"latest":[row],"history":[row]})
                self.assertEqual(latest["fixture_a"][0],row)
                self.assertEqual(len(history),1)

    def test_profile_counts_first_success_can_replace_a_newer_failed_attempt(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            k = wu.RECOVERY_COUNTS
            failed = {"username":"fixture_a","followers":"","following":"",
                      "checked_at":"2026-12-09T13:00:00Z","status":"error",
                      "source":"fixture","approximate":False}
            successful = {**failed,"followers":"42","following":"3",
                          "checked_at":"2026-12-09T12:00:00Z","status":"ok"}
            first = {**self.values(),k:json.dumps({"latest":[failed],"history":[]})}
            digest = store.capture(self.OWNER,self.ACCOUNT,first,None)["digest"]
            recovered = {**first,k:json.dumps({"latest":[successful],"history":[successful]})}
            digest = store.capture(self.OWNER,self.ACCOUNT,recovered,digest)["digest"]
            with self.assertRaisesRegex(ValueError,"downgrade"):
                store.capture(self.OWNER,self.ACCOUNT,
                              {**first,k:json.dumps({"latest":[failed],"history":[successful]})},digest)
            self.assertEqual(store.preview(self.OWNER,self.ACCOUNT)["generation"]["digest"],digest)


    def test_empty_compact_history_and_count_envelopes_are_not_recovery_evidence(self):
        with TemporaryDirectory() as tmp:
            store = wu.WorkspaceRecovery(Path(tmp))
            values={"ig_v69_profile_history":'{"__igcHistoryCompact":3,"dictionary":[],"rows":[]}',
                    wu.RECOVERY_COUNTS:'{"latest":[],"history":[]}'}
            with self.assertRaisesRegex(ValueError,"Empty recovery"):
                store.capture(self.OWNER,self.ACCOUNT,values,None)
            self.assertIsNone(store.preview(self.OWNER,self.ACCOUNT)["generation"])

