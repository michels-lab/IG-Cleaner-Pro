"""Owner-directed release is single-use; source green never authorizes future tags."""
import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from release_readiness_gate import ReleaseBlocked,REQUIRED_ACCEPTANCE,check_readiness

CONFIG=ROOT/"release"/"release-readiness.json"

class OwnerCompletionReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.current=json.loads(CONFIG.read_text(encoding="utf-8"))
        self.valid=deepcopy(self.current)
        self.valid.pop("owner_device_review_release_override",None)
        self.valid["release_hold"]=False
        self.valid["next_version"]=self.current["next_version"]
        self.valid["critical_acceptance"]={name:True for name in REQUIRED_ACCEPTANCE}
        self.valid["owner_final_acceptance"]={
          "approved":True,"release_tag":self.current["next_version"],
          "evidence":"owner-provided explicit post-install real-world sign-off"
        }
        self.closed={n:"closed" for n in self.valid["required_closed_issues"]}

    def test_consumed_publication_history_and_explicit_next_release_override(self):
        self.assertFalse(self.current['owner_final_acceptance']['approved'])
        next_tag = self.current['next_version']
        override = self.current['owner_device_review_release_override']
        history = self.current['owner_device_review_release_override_history']
        consumed = [item for item in history if item.get('release_tag') == 'v120.79']
        self.assertEqual(len(consumed), 1)
        self.assertTrue(any(x.get('consumed_by_release') == 'v120.80' and x.get('authorized') is False for x in history),
          'The earlier stable review authorization must remain consumed in history')
        self.assertIs(consumed[0]['authorized'], False)
        self.assertEqual(consumed[0]['consumed_by_release'], 'v120.79')
        self.assertEqual(consumed[0]['consumed_run'], 44204338029)
        self.assertTrue(override['physical_tests_deferred'])
        prior90 = [item for item in history if item.get('release_tag') == 'v120.90']
        self.assertEqual(len(prior90), 1)
        self.assertIs(prior90[0]['authorized'], False)
        self.assertEqual(prior90[0]['consumed_by_release'], 'v120.90')
        self.assertEqual(prior90[0]['consumed_run'], 52471889311)
        prior = [item for item in history if item.get('release_tag') == 'v120.81']
        self.assertEqual(len(prior), 1)
        self.assertIs(prior[0]['authorized'], False)
        self.assertEqual(prior[0]['consumed_by_release'], 'v120.81')
        self.assertEqual(prior[0]['consumed_run'], 45319438358)
        previous = [item for item in history if item.get('release_tag') == 'v120.82']
        self.assertEqual(len(previous), 1)
        self.assertIs(previous[0]['authorized'], False)
        self.assertEqual(previous[0]['consumed_by_release'], 'v120.82')
        self.assertEqual(previous[0]['consumed_run'], 45358286199)
        prior83 = [item for item in history if item.get('release_tag') == 'v120.83']
        self.assertEqual(len(prior83), 1)
        self.assertIs(prior83[0]['authorized'], False)
        self.assertEqual(prior83[0]['consumed_by_release'], 'v120.83')
        self.assertEqual(prior83[0]['consumed_run'], 45568444602)
        prior84 = [item for item in history if item.get('release_tag') == 'v120.84']
        self.assertEqual(len(prior84), 1)
        self.assertIs(prior84[0]['authorized'], False)
        self.assertEqual(prior84[0]['consumed_by_release'], 'v120.84')
        self.assertEqual(prior84[0]['consumed_run'], 50212948526)
        prior85 = [item for item in history if item.get('release_tag') == 'v120.85']
        self.assertEqual(len(prior85), 1)
        self.assertIs(prior85[0]['authorized'], False)
        self.assertEqual(prior85[0]['consumed_by_release'], 'v120.85')
        self.assertEqual(prior85[0]['consumed_run'], 50259665938)
        prior86 = [item for item in history if item.get('release_tag') == 'v120.86']
        self.assertEqual(len(prior86), 1)
        self.assertIs(prior86[0]['authorized'], False)
        self.assertEqual(prior86[0]['consumed_by_release'], 'v120.86')
        self.assertEqual(prior86[0]['consumed_run'], 50384333158)
        prior87 = [item for item in history if item.get('release_tag') == 'v120.87']
        self.assertEqual(len(prior87), 1)
        self.assertIs(prior87[0]['authorized'], False)
        self.assertEqual(prior87[0]['consumed_by_release'], 'v120.87')
        self.assertEqual(prior87[0]['consumed_run'], 51229029817)
        prior88 = [item for item in history if item.get('release_tag') == 'v120.88']
        self.assertEqual(len(prior88), 1)
        self.assertIs(prior88[0]['authorized'], False)
        self.assertEqual(prior88[0]['consumed_by_release'], 'v120.88')
        self.assertEqual(prior88[0]['consumed_run'], 51632224084)
        self.assertTrue(override['automated_publisher_gates_required'])
        request = json.loads((ROOT/'.michelslab/release-request.json').read_text(encoding='utf-8'))
        self.assertEqual(override['previous_published_release'], request['previous_stable_release'])
        prior91 = [item for item in history if item.get('release_tag') == 'v120.91']
        self.assertEqual(len(prior91), 1)
        self.assertIs(prior91[0]['authorized'], False)
        self.assertEqual(prior91[0]['consumed_by_release'], 'v120.91')
        self.assertEqual(prior91[0]['consumed_run'], 52500802638)
        prior92 = [item for item in history if item.get('release_tag') == 'v120.92']
        self.assertEqual(len(prior92), 1)
        self.assertIs(prior92[0]['authorized'], False)
        self.assertEqual(prior92[0]['consumed_run'], 52530683988)
        prior93 = [item for item in history if item.get('release_tag') == 'v120.93']
        self.assertEqual(len(prior93), 1)
        self.assertIs(prior93[0]['authorized'], False)
        self.assertEqual(prior93[0]['consumed_run'], 52627740364)
        prior94 = [item for item in history if item.get('release_tag') == 'v120.94']
        self.assertEqual(len(prior94), 1)
        self.assertIs(prior94[0]['authorized'], False)
        self.assertEqual(prior94[0]['consumed_by_release'], 'v120.94')
        self.assertEqual(prior94[0]['consumed_run'], 52643358549)
        prior95 = [item for item in history if item.get('release_tag') == 'v120.95']
        self.assertEqual(len(prior95), 1)
        self.assertIs(prior95[0]['authorized'], False)
        self.assertEqual(prior95[0]['consumed_by_release'], 'v120.95')
        self.assertEqual(prior95[0]['consumed_run'], 52681602766)
        prior96 = [item for item in history if item.get('release_tag') == 'v120.96']
        self.assertEqual(len(prior96), 1)
        self.assertIs(prior96[0]['authorized'], False)
        self.assertEqual(prior96[0]['consumed_by_release'], 'v120.96')
        self.assertEqual(prior96[0]['consumed_run'], 52731079500)
        prior97 = [item for item in history if item.get('release_tag') == 'v120.97']
        self.assertEqual(len(prior97), 1)
        self.assertIs(prior97[0]['authorized'], False)
        self.assertEqual(prior97[0]['consumed_by_release'], 'v120.97')
        self.assertEqual(prior97[0]['consumed_run'], 52780348176)
        active = request.get('authorized') is True and request.get('status') in ('requested', 'authorized')
        if active:
            self.assertIs(self.current['release_hold'], False)
            self.assertEqual(request['tag'], next_tag)
            self.assertTrue(override['authorized'])
            self.assertEqual(override['release_tag'], next_tag)
            self.assertEqual(next_tag, request['tag'])
            self.assertEqual(override['owner_direct_quote'], 'No me vuelvas a preguntar si quiero publicar una app, si quiero y recuérdalo en el Main repo, nunca se debe bloquear una publicación por qué yo no autoricé')
            self.assertEqual(override['source'], 'owner-standing-final-publication-2026-12-29')
            check_readiness(self.current, next_tag, {})
            for key, wrong in (
                ('release_tag', 'v120.77'), ('source', 'old authorization'),
                ('owner_direct_quote', 'publish anything'), ('consumed_run', 45568444602),
                ('automated_publisher_gates_required', False), ('physical_tests_deferred', False)
            ):
                with self.subTest(key=key):
                    forged = deepcopy(self.current)
                    forged['owner_device_review_release_override'][key] = wrong
                    with self.assertRaises(ReleaseBlocked):
                        check_readiness(forged, next_tag, {})
            forged = deepcopy(self.current)
            forged['release_hold'] = True
            with self.assertRaises(ReleaseBlocked):
                check_readiness(forged, next_tag, {})
            forged = deepcopy(self.current)
            forged['owner_device_review_release_override_history'].append({'consumed_by_release': next_tag})
            with self.assertRaises(ReleaseBlocked):
                check_readiness(forged, next_tag, {})
        else:
            self.assertFalse(override['authorized'])
            with self.assertRaises(ReleaseBlocked):
                check_readiness(self.current, next_tag, {})
        for old in ('v120.76', 'v120.77', 'v120.78', 'v120.79', 'v120.80', 'v120.81', 'v120.82', 'v120.83', 'v120.84', 'v120.85', 'v120.86', 'v120.87', 'v120.88', 'v120.89', 'v120.90', 'v120.91', 'v120.92', 'v120.93', 'v120.94', 'v120.95', 'v120.96', 'v120.97'):
            if old == next_tag:
                continue
            with self.subTest(old_tag=old), self.assertRaises(ReleaseBlocked):
                check_readiness(self.current, old, {})
        self.assertTrue(any(not value for value in self.current['critical_acceptance'].values()))
        if request.get('status') == 'published':
            self.assertEqual(request.get('tag'), override['release_tag'])
            major, minor = request['tag'].split('.')
            self.assertEqual(self.current['next_version'], f'{major}.{int(minor)+1}')
            self.assertFalse(request.get('authorized'))
            self.assertEqual(override.get('consumed_by_release'), request['tag'])
            self.assertEqual(override.get('consumed_run'), request['published_run'])

    def test_green_ci_does_not_override_owner_hold(self):
        case=deepcopy(self.valid)
        case["release_hold"]=True
        with self.assertRaises(ReleaseBlocked):
            check_readiness(case,self.current["next_version"],self.closed)

    def test_missing_or_partial_owner_acceptance_blocks(self):
        for approval in (None,{},{"approved":False,"release_tag":self.current["next_version"],"evidence":"x"*16}):
            case=deepcopy(self.valid);case["owner_final_acceptance"]=approval
            with self.subTest(approval=approval),self.assertRaises(ReleaseBlocked):
                check_readiness(case,self.current["next_version"],self.closed)

    def test_any_unverified_product_critical_acceptance_blocks(self):
        for item in REQUIRED_ACCEPTANCE:
            case=deepcopy(self.valid);case["critical_acceptance"][item]=False
            with self.subTest(item=item),self.assertRaisesRegex(ReleaseBlocked,"acceptance incomplete"):
                check_readiness(case,self.current["next_version"],self.closed)

    def test_open_or_unverified_issue_blocks(self):
        for number in self.valid["required_closed_issues"]:
            for value in ("open",None):
                states=dict(self.closed)
                if value:states[number]=value
                else:states.pop(number)
                with self.subTest(issue=number,value=value),self.assertRaisesRegex(ReleaseBlocked,f"Issue #{number}"):
                    check_readiness(self.valid,self.current["next_version"],states)

    def test_cannot_drop_blocker_from_release_gate(self):
        for n in (164,172,173,176):
            case=deepcopy(self.valid);case["required_closed_issues"].remove(n)
            with self.subTest(issue=n),self.assertRaisesRegex(ReleaseBlocked,"weaker than P0"):
                check_readiness(case,self.current["next_version"],self.closed)

    def test_owner_acceptance_for_wrong_version_never_works(self):
        with self.assertRaisesRegex(ReleaseBlocked,"does not match"):
            check_readiness(self.valid,"v120.85",self.closed)
        case=deepcopy(self.valid)
        case["owner_final_acceptance"]["release_tag"]="v120.85"
        with self.assertRaises(ReleaseBlocked):
            check_readiness(case,self.current["next_version"],self.closed)

    def test_official_publisher_verifies_authorization_twice(self):
        workflow=(ROOT/".github/workflows/release.yml").read_text(encoding="utf-8")
        cmd="tools/release_readiness_gate.py"
        self.assertGreaterEqual(workflow.count(cmd),2)
        self.assertGreater(workflow.rfind(cmd,0,workflow.index('gh release create "$TAG"')),workflow.index("if enabled:"))
        self.assertIn("issues: read",workflow)
        self.assertIn("GH_TOKEN:",workflow)

    def test_finished_app_requires_all_closed_issues_and_authorization(self):
        check_readiness(self.valid,self.current["next_version"],self.closed)

if __name__=="__main__":
    unittest.main()
