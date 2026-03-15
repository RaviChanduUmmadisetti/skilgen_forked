from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from skilgen.core.context import build_codebase_context
from skilgen.core.requirements import load_requirements


class ContextTests(unittest.TestCase):
    def test_build_codebase_context_includes_domains_and_skill_tree(self) -> None:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            requirements = root / "requirements.md"
            requirements.write_text("Backend API endpoints\nFrontend routes\n", encoding="utf-8")
            (root / "skills" / "langchain").mkdir(parents=True)
            (root / "skills" / "langchain" / "SKILL.md").write_text("langchain", encoding="utf-8")
            context = build_codebase_context(root, load_requirements(requirements))
            domain_names = {record.name for record in context.detected_domains}
            self.assertIn("requirements", domain_names)
            self.assertIn("backend", domain_names)
            self.assertIn("frontend", domain_names)
            self.assertIn("langchain", domain_names)
            self.assertTrue(context.skill_tree)


if __name__ == "__main__":
    unittest.main()
