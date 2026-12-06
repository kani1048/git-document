import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ENTRYPOINT = Path(__file__).resolve().parents[1] / "skills/git-document/scripts/git_docmount.py"


class PluginEntrypointTests(unittest.TestCase):
    def test_bundled_entrypoint_works_from_another_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            root.mkdir()
            def git(*args):
                subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
            git("init", "-q", "-b", "main")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.invalid")
            git("commit", "-q", "--allow-empty", "-m", "initial")
            result = subprocess.run(
                [sys.executable, str(ENTRYPOINT), "--repo", str(root), "mount"],
                cwd=directory, check=True, capture_output=True, text=True,
            )
            output = json.loads(result.stdout)
            self.assertEqual(output["path"], str(root / ".docs-store"))
            self.assertTrue(output["mounted"])


if __name__ == "__main__":
    unittest.main()
