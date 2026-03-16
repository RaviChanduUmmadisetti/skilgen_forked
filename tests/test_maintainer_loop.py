from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys
import unittest


class MaintainerLoopTests(unittest.TestCase):
    def test_autoresearch_loop_runs_delivery_and_tests(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        script = repo_root / "maintainers" / "autoresearch_delivery_loop.py"

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            requirements = root / "requirements.md"
            requirements.write_text("Backend endpoint\nFrontend route\n", encoding="utf-8")

            result = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "--requirements",
                    str(requirements),
                    "--project-root",
                    str(root),
                    "--test-command",
                    f"{sys.executable} -c pass",
                ],
                text=True,
                capture_output=True,
                check=True,
            )

            payload = json.loads(result.stdout)
            self.assertEqual(payload["tests"]["status"], "passed")
            self.assertTrue(payload["generated_files"])
            self.assertTrue((root / "TRACEABILITY.md").exists())


if __name__ == "__main__":
    unittest.main()
