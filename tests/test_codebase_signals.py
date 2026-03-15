from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from skilgen.agents.codebase_signals import analyze_codebase


class CodebaseSignalsTests(unittest.TestCase):
    def test_analyze_codebase_detects_routes_components_and_tests(self) -> None:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "api" / "routes").mkdir(parents=True)
            (root / "api" / "routes" / "users.py").write_text("def handler():\n    return {}\n", encoding="utf-8")
            (root / "services").mkdir(parents=True)
            (root / "services" / "users_service.py").write_text("def run():\n    return True\n", encoding="utf-8")
            (root / "src" / "routes").mkdir(parents=True)
            (root / "src" / "routes" / "dashboard.tsx").write_text("export default function Dashboard() { return null; }\n", encoding="utf-8")
            (root / "src" / "components").mkdir(parents=True)
            (root / "src" / "components" / "SkillCard.tsx").write_text("export function SkillCard() { return null; }\n", encoding="utf-8")
            (root / "tests").mkdir(parents=True)
            (root / "tests" / "users_test.py").write_text("def test_users():\n    assert True\n", encoding="utf-8")

            signals = analyze_codebase(root)

            self.assertIn("api/routes/users.py", signals.backend_routes)
            self.assertIn("src/routes/dashboard.tsx", signals.frontend_routes)
            self.assertIn("src/components/SkillCard.tsx", signals.components)
            self.assertIn("services/users_service.py", signals.services)
            self.assertIn("tests/users_test.py", signals.tests)


if __name__ == "__main__":
    unittest.main()
