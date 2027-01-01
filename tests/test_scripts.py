import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def run(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)],
                          capture_output=True, text=True)


class ScriptTests(unittest.TestCase):
    def test_example_matches_its_manifest(self):
        r = run("verify.py", ROOT / "example" / "files", ROOT / "example" / "manifest.csv")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("OK  sample.txt", r.stdout)

    def test_known_hash(self):
        text = (ROOT / "example" / "manifest.csv").read_text().splitlines()[1]
        self.assertIn("18f873977daa65241b7d1a4219c952c20628386f65b65da1b4a460fecbc750de", text)

    def test_round_trip_and_failures(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "files"
            folder.mkdir()
            (folder / "a.txt").write_text("one")
            (folder / "b.txt").write_text("two")
            manifest = Path(tmp) / "manifest.csv"
            self.assertEqual(run("make_manifest.py", folder, manifest).returncode, 0)
            self.assertEqual(run("verify.py", folder, manifest).returncode, 0)
            (folder / "a.txt").write_text("changed")
            r = run("verify.py", folder, manifest)
            self.assertEqual(r.returncode, 1)
            self.assertIn("CHANGED  a.txt", r.stdout)
            (folder / "a.txt").write_text("one")
            (folder / "b.txt").unlink()
            self.assertIn("MISSING  b.txt", run("verify.py", folder, manifest).stdout)
            (folder / "b.txt").write_text("two")
            (folder / "c.txt").write_text("extra")
            self.assertIn("EXTRA  c.txt", run("verify.py", folder, manifest).stdout)


if __name__ == "__main__":
    unittest.main()
