"""Offline manual Focus navigation uses existing Automations Chrome, never action WAL."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch, MagicMock
from types import SimpleNamespace
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from profile_actions import ActionRobot
from action_chrome_profiles import ActionChromeProfiles
from chrome_lane_interlock import ChromeLaneLease, ChromeLaneBusy

OWNER="u_ab_8"
A="ig_accounta"
B="ig_accountb"

class ManualProfileNavigationTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.legacy=self.root/"legacy"
        self.data=self.root/"journal"
        self.store=ActionChromeProfiles(self.legacy)
        self.robot=ActionRobot(SimpleNamespace(),self.data,self.legacy,
                               session_for_scope=self.store.directory)
        self.chrome=self.root/"chrome.exe"
        self.chrome.write_text("fake executable")
        self.first=self.store.directory(OWNER,A)
        self.second=self.store.directory(OWNER,B)
        for folder in (self.first,self.second):
            folder.mkdir(parents=True)
            (folder/"Local State").write_text("opaque marker; never parsed")
        self.legacy.mkdir()
        (self.legacy/"Local State").write_text("separate Profile Counts session")
        self.data.mkdir()
        self.wal=self.robot._base_for(OWNER,A,"unfollow")
        self.wal.write_bytes(b"{}")

    def request(self,account=A,users=None,owner=OWNER):
        return {"owner":owner,"account":account,"usernames":users if users is not None else ["first.target","second.target"]}

    def test_same_existing_automation_directory_no_journal_side_effects(self):
        before={p.name:p.read_bytes() for p in self.data.iterdir()}
        with patch("profile_actions.shutil.which",return_value=str(self.chrome)), patch("profile_actions.subprocess.Popen") as launch:
            for account,folder in ((A,self.first),(B,self.second),(A,self.first)):
                result=self.robot.open_manual_profiles(self.request(account))
                self.assertEqual(result["account"],account)
                self.assertEqual(result["usernames"],["first.target","second.target"])
                self.assertFalse(result["relationship_action"])
                self.assertFalse(result["login_verified"])
                argv=launch.call_args.args[0]
                self.assertIn("--user-data-dir="+str(folder),argv)
                self.assertEqual(argv[-2:],["https://www.instagram.com/first.target/","https://www.instagram.com/second.target/"])
                self.assertNotIn("--user-data-dir="+str(self.legacy),argv)
            self.assertEqual(launch.call_count,3)
        self.assertEqual({p.name:p.read_bytes() for p in self.data.iterdir()},before)

    def test_missing_session_invalid_targets_and_worker_fail_closed(self):
        (self.second/"Local State").unlink()
        with patch("profile_actions.shutil.which",return_value=str(self.chrome)), patch("profile_actions.subprocess.Popen") as launch:
            # A fully initialized Counts session must NOT be used to replace B's missing action session.
            result=self.robot.open_manual_profiles(self.request(B))
            self.assertEqual(result["status"],"sign_in_requested")
            self.assertEqual(result["usernames"],[])
            self.assertFalse(result["login_verified"])
            self.assertIn("--user-data-dir="+str(self.second),launch.call_args.args[0])
            self.assertNotIn("--user-data-dir="+str(self.legacy),launch.call_args.args[0])
            self.assertEqual(launch.call_args.args[0][-1],"https://www.instagram.com/")
            launch.reset_mock()
            for bad in ([],["first.target","first.target"],["https://www.instagram.com/target/"],["--new-tab"],[object()],["target"]*101):
                with self.assertRaises(ValueError):
                    self.robot.open_manual_profiles(self.request(users=bad))
            with self.assertRaises(ValueError):
                self.robot.open_manual_profiles(self.request(owner="signed_out"))
            with ChromeLaneLease(self.first):
                with self.assertRaises(ChromeLaneBusy):
                    self.robot.open_manual_profiles(self.request())
            self.robot.worker=MagicMock()
            self.robot.worker.is_alive.return_value=True
            self.robot.owner,self.robot.account=OWNER,A
            with self.assertRaisesRegex(ValueError,"Pause the action robot"):
                self.robot.open_manual_profiles(self.request())
            launch.assert_not_called()
        self.assertEqual(list(self.data.iterdir()),[self.wal])

    def test_explicit_sign_in_keeps_primary_and_counts_independent(self):
        from profile_counts_bridge import Collector
        secondary_counts=self.root/"instagram-browser-secondary"
        collector=Collector(self.root/"counts-data",secondary_counts)
        before={p.name:p.read_bytes() for p in self.data.iterdir()}
        first_marker=(self.first/"Local State").read_bytes()
        with patch("profile_actions.shutil.which",return_value=str(self.chrome)), patch("profile_actions.subprocess.Popen") as launch:
            result=self.robot.open_login(self.request(B))
            self.assertEqual(result["lane"],"actions")
            self.assertEqual(result["status"],"sign_in_requested")
            self.assertIn("--user-data-dir="+str(self.second),launch.call_args.args[0])
            result=collector.open_login(self.request(B))
            self.assertEqual(result["lane"],"counts")
            self.assertFalse(result["login_verified"])
            self.assertIn("--user-data-dir="+str(secondary_counts.resolve()),launch.call_args.args[0])
            self.assertEqual(launch.call_count,2)
            for call in launch.call_args_list:
                self.assertNotIn("--user-data-dir="+str(self.first),call.args[0])
                self.assertEqual(call.args[0][-1],"https://www.instagram.com/")
            with ChromeLaneLease(self.second):
                with self.assertRaises(ChromeLaneBusy):
                    self.robot.open_login(self.request(B))
            with ChromeLaneLease(secondary_counts):
                with self.assertRaises(ChromeLaneBusy):
                    collector.open_login(self.request(B))
            self.assertEqual(launch.call_count,2)
        self.assertEqual((self.first/"Local State").read_bytes(),first_marker)
        self.assertEqual({p.name:p.read_bytes() for p in self.data.iterdir()},before)

    def test_failed_spawn_releases_lane_no_action_visits(self):
        with patch("profile_actions.shutil.which",return_value=str(self.chrome)), patch("profile_actions.subprocess.Popen",side_effect=OSError("fixture fail")):
            with self.assertRaisesRegex(ValueError,"Unable to open saved Automations Chrome"):
                self.robot.open_manual_profiles(self.request())
        with ChromeLaneLease(self.first):
            pass
        self.assertEqual(list(self.data.iterdir()),[self.wal])

    def test_bridge_requires_token_and_routes_without_journal(self):
        import http.client
        import json
        import threading
        from profile_counts_bridge import Collector, build_server
        collector=Collector(self.root/"bridge-data",self.root/"bridge-legacy")
        server=build_server(collector,"fixture-token",0)
        worker=threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        def post(token,account=A,endpoint="/api/actions/open-manual-profiles"):
            conn=http.client.HTTPConnection("127.0.0.1",server.server_address[1],timeout=5)
            try:
                conn.request("POST",endpoint,
                             body=json.dumps(self.request(account)),
                             headers={"Origin":"null","Content-Type":"application/json",
                                      "X-IGC-Bridge-Token":token})
                response=conn.getresponse()
                return response.status,json.loads(response.read())
            finally:
                conn.close()
        try:
            folder=server.actions._browser_session_for(OWNER,A)
            folder.mkdir(parents=True)
            (folder/"Local State").write_text("fixture")
            with patch("profile_actions.shutil.which",return_value=str(self.chrome)), patch("profile_actions.subprocess.Popen") as launch:
                self.assertEqual(post("wrong-token")[0],403)
                status,pending=post("fixture-token",B)
                self.assertEqual(status,200)
                self.assertEqual(pending["status"],"sign_in_requested")
                self.assertEqual(pending["usernames"],[])
                self.assertIn("--user-data-dir="+str(server.actions._browser_session_for(OWNER,B)),launch.call_args.args[0])
                launch.reset_mock()
                status,response=post("fixture-token")
                self.assertEqual(status,200)
                self.assertFalse(response["relationship_action"])
                self.assertEqual(response["account"],A)
                launch.assert_called_once()
                for endpoint,lane in (("/api/actions/open-login","actions"),("/api/open-login","counts")):
                    self.assertEqual(post("wrong-token",B,endpoint)[0],403)
                    code,opened=post("fixture-token",B,endpoint)
                    self.assertEqual(code,200)
                    self.assertEqual(opened["lane"],lane)
                    self.assertEqual(opened["status"],"sign_in_requested")
                    self.assertFalse(opened["login_verified"])
                    self.assertFalse(opened["relationship_action"])
                self.assertEqual(launch.call_count,3)
            self.assertFalse(server.actions._base_for(OWNER,A,"unfollow").exists())
            self.assertFalse(server.actions._manual_review_visits_file_for(OWNER,A,"unfollow").exists())
        finally:
            server.shutdown()
            worker.join(timeout=5)
            server.server_close()

if __name__=="__main__":
    unittest.main()
