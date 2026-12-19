"""build_paths: a rebuilt lock is made neutral by the tool, and CI's check finds a home path in a shipped file.

    python3 -m unittest discover -s scripts -p 'test_*.py'
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_paths  # noqa: E402


def lock_as_metisc_writes_it(domains, iface):
    """The shape of metisc's image.lock (office.image.v-f204ed9fc1db's): members with their path and includes, each
    include in a place, and the places themselves."""
    return json.dumps({"members": [{"name": "office_director",
                                    "source": {"place": "dir", "path": "%s/office_director" % domains},
                                    "includes": [{"name": "iface/director_domain.llp", "place": "std",
                                                  "path": "%s/director_domain.llp" % iface},
                                                 {"name": "../shared/home_map.llp", "place": "root",
                                                  "path": "%s/shared/home_map.llp" % domains}]}],
                       "places": {"root": str(domains), "std": str(iface), "home": str(domains)},
                       "image": "0123456789ab"}, indent=2)


class NeutralLock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name) / "home" / "someone" / "src"     # a machine's own folder, as on a laptop
        self.domains = root / "nina-personality-plugin" / "domains"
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
        self.assertIn('"/build/personality-plugin/domains/office_director"', text)
        self.assertIn('"/build/metis-lang/iface/director_domain.llp"', text)
        self.assertEqual(json.loads(text)["places"], {"root": "/build/personality-plugin/domains",
                                                      "std": "/build/metis-lang/iface",
                                                      "home": "/build/personality-plugin/domains"})

    def test_control_a_lock_left_as_built_is_found(self):
        self.assertEqual(len(build_paths.carrying([self.lock])), 1)

    def test_a_home_path_it_does_not_know_is_not_hidden(self):
        self.lock.write_text(self.lock.read_text() + '\n"/home/someone/elsewhere/x.llp"\n')
        self.assertEqual(build_paths.neutral(self.domains), [self.lock])

    def test_an_iface_in_a_folder_of_any_name(self):
        # nina-controller's compiler: ~/repo/r4t/metis-lang-abi4 (the lock's "std" says which iface it used)
        iface = Path(self.tmp.name) / "home" / "someone" / "repo" / "metis-lang-abi4" / "iface"
        self.lock.write_text(lock_as_metisc_writes_it(self.domains, iface))
        self.assertEqual(build_paths.neutral(self.domains), [])
        text = self.lock.read_text()
        self.assertNotIn("metis-lang-abi4", text)
        self.assertEqual(json.loads(text)["places"]["std"], "/build/metis-lang/iface")
        self.assertIn('"/build/metis-lang/iface/director_domain.llp"', text)

    def test_domains_reached_another_way_named_by_the_lock(self):
        # certify run from another checkout of the plugin than the one named: the lock's root and home still say it
        other = Path(self.tmp.name) / "home" / "someone" / "elsewhere" / "domains"
        self.lock.write_text(lock_as_metisc_writes_it(other, self.iface))
        self.assertEqual(build_paths.neutral(self.domains), [])
        self.assertIn('"/build/personality-plugin/domains/office_director"', self.lock.read_text())

    def test_a_neutral_lock_stays_as_it_is(self):
        build_paths.neutral(self.domains)
        once = self.lock.read_text()
        self.assertEqual(build_paths.neutral(self.domains), [])
        self.assertEqual(self.lock.read_text(), once)

    def test_check_with_no_files_checks_the_tracked_build(self):
        repo = Path(self.tmp.name) / "repo"
        lock = repo / "domains" / "build" / "office.image.v-0123456789ab" / "image.lock"
        lock.parent.mkdir(parents=True)
        git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True)
        git("init", "-q")
        self.assertEqual(build_paths.tracked(repo), [])   # none tracked: main refuses (exit 2), never passes
        lock.write_text('{"std": "/home/someone/metis/iface"}')
        git("add", "domains/build")
        self.assertEqual(build_paths.tracked(repo), [lock])
        self.assertEqual(len(build_paths.carrying(build_paths.tracked(repo))), 1)

    def test_check_refuses_when_there_is_nothing_to_check(self):
        old = build_paths.tracked
        build_paths.tracked = lambda repo=None: []
        try:
            self.assertEqual(build_paths.main(["check"]), 2)
        finally:
            build_paths.tracked = old

    def test_ci_finds_a_mac_home_too(self):
        f = Path(self.tmp.name) / "office.build"
        f.write_text("member x /Users/someone/nina/domains/x\n")
        self.assertEqual(len(build_paths.carrying([f])), 1)
        f.write_text("member x 0123abcd\n")
        self.assertEqual(build_paths.carrying([f]), [])


if __name__ == "__main__":
    unittest.main()
