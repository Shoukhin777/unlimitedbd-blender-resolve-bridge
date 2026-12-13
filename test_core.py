# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(len(run(E)["frames"]),2)
    def test_missing(self):
        self.assertRaises(ValueError,run,dict(E,frames=E["frames"][:1]))
    def test_ordering(self):
        self.assertRaises(ValueError,run,dict(E,frames=E["frames"][::-1]))
    def test_invalid_format(self):
        self.assertRaises(ValueError,run,dict(E,extension="mp4"))
    def test_actual_hash(self):
        from core import verify
        import hashlib
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);d=copy.deepcopy(E)
            for x in d["frames"]:
                data=b"fixture";(p/("frame-%06d.png"%x["index"])).write_bytes(data);x.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
            self.assertTrue(verify(d,p)["verified"]);(p/"frame-000001.png").write_bytes(b"corrupt");self.assertRaises(ValueError,verify,d,p)
    def test_api_import(self):
        from core import import_sequence
        app=MagicMock();p=app.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value=E["project"];pool=p.GetMediaPool.return_value;pool.ImportMedia.return_value=[object()]
        with patch("core.verify"),tempfile.TemporaryDirectory() as td:self.assertTrue(import_sequence(E,td,app)["imported"]);self.assertEqual(pool.ImportMedia.call_args.args[0][0]["EndIndex"],2)
    def test_project_guard(self):
        from core import import_sequence
        app=MagicMock();p=app.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value="Different"
        with patch("core.verify"):self.assertRaises(ValueError,import_sequence,E,"unused",app);p.GetMediaPool.assert_not_called()
