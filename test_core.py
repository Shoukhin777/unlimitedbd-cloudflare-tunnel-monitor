# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_healthy(self):
        self.assertTrue(run(E)["tunnel_ready"])
    def test_degraded(self):
        d=copy.deepcopy(E);d["fixture"]["result"]["status"]="degraded";self.assertFalse(run(d)["tunnel_ready"])
    def test_deleted(self):
        d=copy.deepcopy(E);d["fixture"]["result"]["deleted_at"]="example";self.assertFalse(run(d)["tunnel_ready"])
    def test_api_failure(self):
        self.assertRaises(ValueError,run,{"fixture":{"success":False}})
    def test_no_origin_claim(self):
        self.assertFalse(run(E)["origin_verified"])
    def test_live_mock(self):
        from core import live
        with patch.dict("os.environ",{"CLOUDFLARE_API_TOKEN":"synthetic"}),patch("core.get",return_value=E["fixture"]) as q:self.assertTrue(live({"account_id":"a"*32,"tunnel_id":"00000000-0000-0000-0000-000000000000"})["tunnel_ready"]);self.assertEqual(q.call_args.args[0],"https://api.cloudflare.com")
