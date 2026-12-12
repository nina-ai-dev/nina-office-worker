"""build_paths: a rebuilt lock is made neutral by the tool, and CI's check finds a home path in a shipped file.

    python3 -m unittest discover -s scripts -p 'test_*.py'
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_paths  # noqa: E402


def lock_as_metisc_writes_it(domains, iface):
    return json.dumps({"members": [{"path": "%s/office_director" % domains,
                                    "files": [{"path": "%s/director_domain.llp" % iface},
                                              {"path": "%s/shared/home_map.llp" % domains}]}],
                       "std": str(iface)}, indent=2)


class NeutralLock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name) / "home" / "someone" / "src"     # a machine's own folder, as on a laptop
        self.domains = root / "nina-office-worker" / "domains"
        self.iface = root / "packages" / "metis-lang" / "iface"
        self.lock = self.domains / "build" / "office.image.v-0123456789ab" / "image.lock"
        self.lock.parent.mkdir(parents=True)
        self.lock.write_text(lock_as_metisc_writes_it(self.domains, self.iface))

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_rebuilt_lock_is_made_neutral(self):
        self.assertEqual(build_paths.neutral(self.domains), [])
        text = self.lock.read_text()
        self.assertNotIn(self.tmp.name, text)
        self.assertEqual(build_paths.carrying([self.lock]), [])
        self.assertIn('"/build/office-worker/domains/office_director"', text)
        self.assertIn('"/build/metis-lang/iface/director_domain.llp"', text)
        self.assertIn('"std": "/build/metis-lang/iface"', text)
        json.loads(text)   # still the lock

    def test_control_a_lock_left_as_built_is_found(self):
        self.assertEqual(len(build_paths.carrying([self.lock])), 1)

    def test_a_home_path_it_does_not_know_is_not_hidden(self):
        self.lock.write_text(self.lock.read_text() + '\n"/home/someone/elsewhere/x.llp"\n')
        self.assertEqual(build_paths.neutral(self.domains), [self.lock])

    def test_ci_finds_a_mac_home_too(self):
        f = Path(self.tmp.name) / "office.build"
        f.write_text("member x /Users/someone/nina/domains/x\n")
        self.assertEqual(len(build_paths.carrying([f])), 1)
        f.write_text("member x 0123abcd\n")
        self.assertEqual(build_paths.carrying([f]), [])


if __name__ == "__main__":
    unittest.main()
