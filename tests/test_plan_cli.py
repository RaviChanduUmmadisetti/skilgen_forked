import json
import subprocess
import sys
import unittest


class PlanCliTests(unittest.TestCase):
    def test_plan_command_outputs_steps(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "skilgen.cli.main", "plan", "--requirements", "docs/Skilgen_PRD_v2.docx", "--project-root", "."],
            text=True,
            capture_output=True,
            check=True,
        )
        payload = json.loads(result.stdout)
        self.assertIn("model", payload)
        self.assertTrue(payload["steps"])


if __name__ == "__main__":
    unittest.main()
