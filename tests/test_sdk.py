from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from skilgen.sdk import (
    analyze_project,
    deliver_project,
    init_project,
    project_report,
    project_status,
    update_project,
    validate_project_outputs,
    watch_project,
)


class SdkTests(unittest.TestCase):
    def test_sdk_end_to_end_flow(self) -> None:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            requirements = root / "requirements.md"
            (root / "api" / "routes").mkdir(parents=True)
            (root / "api" / "routes" / "scan.py").write_text("def handler():\n    return {}\n", encoding="utf-8")
            requirements.write_text("Backend endpoint\nFrontend route\n", encoding="utf-8")

            config_path = init_project(root)
            self.assertTrue(config_path.exists())

            analysis = analyze_project(root, requirements)
            self.assertIn("signals", analysis)

            generated = deliver_project(requirements, root, targets=("skills",), domains=("backend",))
            self.assertTrue(generated)

            dry_run = update_project(requirements, root, targets=("docs",), dry_run=True)
            self.assertTrue(dry_run)
            self.assertFalse((root / "ANALYSIS.md").exists())

            watch_runs = watch_project(requirements, root, once=True)
            self.assertEqual(len(watch_runs), 1)

            status = project_status(root)
            self.assertIn("skill_count", status)

            report = project_report(root)
            self.assertIn("summary", report)

            validation = validate_project_outputs(root)
            self.assertIn("valid", validation)


if __name__ == "__main__":
    unittest.main()
