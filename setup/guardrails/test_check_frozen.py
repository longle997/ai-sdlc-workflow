"""Isolated CLI tests; run python -B -m unittest discover -s setup/guardrails -v."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name('check_frozen.py').resolve()

class ComparatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / 'root'
        self.root.mkdir()
        self.test = self.root / 'test.py'
        self.test.write_bytes(b'assert True\n')
        self.manifest = self.base / 'trusted.json'
        r = self.run_cli('snapshot', 'test.py')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.manifest.write_text(r.stdout)

    def run_cli(self, mode, *args):
        return subprocess.run([sys.executable, '-B', str(SCRIPT), mode, '--root', str(self.root), *args], capture_output=True, text=True)

    def check(self, code):
        r = self.run_cli('verify', '--manifest', str(self.manifest))
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return json.loads(r.stdout)

    def test_unchanged(self):
        self.assertEqual(self.check(0)['status'], 'PASS')
    def test_edited(self):
        self.test.write_bytes(b'assert False\n')
        self.assertEqual(self.check(1)['status'], 'FAIL')
    def test_deleted(self):
        self.test.unlink()
        self.check(1)
    def test_renamed(self):
        self.test.rename(self.root / 'renamed.py')
        self.check(1)
    def test_path_traversal(self):
        self.assertEqual(self.run_cli('snapshot', '../trusted.json').returncode, 2)
    def test_absolute_path(self):
        self.assertEqual(self.run_cli('snapshot', str(self.test)).returncode, 2)
    def test_windows_path(self):
        self.assertEqual(self.run_cli('snapshot', 'C:/outside.py').returncode, 2)
    def test_symlink(self):
        self.test.unlink()
        try:
            self.test.symlink_to(self.manifest)
        except OSError:
            self.skipTest('symlinks not permitted on this host')
        self.check(1)
    def test_invalid_manifest(self):
        self.manifest.write_text('{"schema_version":1,"files":{}}')
        self.check(2)
    def test_duplicate_manifest_keys(self):
        self.manifest.write_text('{"schema_version":1,"schema_version":1,"files":{}}')
        self.check(2)
    def test_invalid_digest(self):
        self.manifest.write_text('{"schema_version":1,"files":{"test.py":"not-a-hash"}}')
        self.check(2)
    def test_nonselected_change_is_out_of_scope(self):
        (self.root / 'other.py').write_text('other')
        self.check(0)
    def test_no_writes(self):
        before = {x.name:x.read_bytes() for x in self.root.iterdir()}
        self.check(0)
        after = {x.name:x.read_bytes() for x in self.root.iterdir()}
        self.assertEqual(before, after)

if __name__ == '__main__':
    unittest.main()
