from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def test_init_creates_config(self) -> None:
        with TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, "-m", "skilgen.cli.main", "init", "--project-root", tmp],
                text=True,
                capture_output=True,
                check=True,
            )
            payload = json.loads(result.stdout)
            self.assertTrue(Path(payload["config_path"]).exists())

    def test_version_outputs_package_version(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "skilgen.cli.main", "--version"],
            text=True,
            capture_output=True,
            check=True,
        )
        self.assertIn("0.1.0", result.stdout)

    def test_analyze_outputs_signal_payload(self) -> None:
        with TemporaryDirectory() as tmp:
            Path(tmp, "api", "routes").mkdir(parents=True)
            Path(tmp, "api", "routes", "scan.py").write_text("def handler():\n    return {}\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "skilgen.cli.main", "analyze", "--project-root", tmp],
                text=True,
                capture_output=True,
                check=True,
            )
            payload = json.loads(result.stdout)
            self.assertIn("signals", payload)
            self.assertIn("backend_routes", payload["signals"])


if __name__ == "__main__":
    unittest.main()
