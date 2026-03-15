from __future__ import annotations

from pathlib import Path

from skilgen.core.models import RequirementsContext


def ensure_file(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def render_feature_inventory(context: RequirementsContext) -> str:
    lines = [
        "# Features",
        "",
        "Search this file before implementing any feature to avoid duplicating work.",
        "",
        "| Feature Name | Domain | Location | Description | Status | Last Modified |",
        "| --- | --- | --- | --- | --- | --- |",
        "| Requirements-driven scan | requirements | `docs/Skilgen_PRD_v2.docx` | Parses the PRD and builds the skill tree and starter scaffold. | active | current |",
    ]
    if context.domains.get("backend"):
        lines.append("| Backend delivery loop | backend | `scripts/autoresearch_delivery_loop.py` | Generates, tests, and can prepare git delivery for backend changes. | active | current |")
    if context.domains.get("frontend"):
        lines.append("| Frontend skill scaffold | frontend | `skills/frontend/SKILL.md` | Captures scalable UI conventions derived from requirements. | active | current |")
    lines.append("")
    return "\n".join(lines)


def render_delivery_module() -> str:
    return """from __future__ import annotations

from pathlib import Path

from skilgen.core.requirements import load_requirements
from skilgen.generators.package import write_project_docs
from skilgen.generators.skills import write_skills


def run_delivery(requirements_path: str | Path, project_root: str | Path = ".") -> list[Path]:
    root = Path(project_root).resolve()
    context = load_requirements(Path(requirements_path).resolve())
    generated = []
    generated.extend(write_project_docs(context, root))
    generated.extend(write_skills(context, root / "skills"))
    return generated
"""


def render_cli_main() -> str:
    return """from __future__ import annotations

import argparse
import json
from pathlib import Path

from skilgen.delivery import run_delivery


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="skilgen", description="Requirements-driven skill and scaffold generator.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan = subparsers.add_parser("scan", help="Generate docs and skills from a requirements file.")
    scan.add_argument("--requirements", required=True)
    scan.add_argument("--project-root", default=".")

    deliver = subparsers.add_parser("deliver", help="Alias for scan for now; intended to grow into full delivery automation.")
    deliver.add_argument("--requirements", required=True)
    deliver.add_argument("--project-root", default=".")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    generated = run_delivery(args.requirements, Path(args.project_root))
    print(json.dumps({"generated_files": [str(path) for path in generated]}, indent=2))


if __name__ == "__main__":
    main()
"""


def render_init_files() -> dict[str, str]:
    return {
        "skilgen/core/__init__.py": "",
        "skilgen/generators/__init__.py": "",
        "skilgen/cli/__init__.py": "",
    }


def write_project_docs(context: RequirementsContext, project_root: Path) -> list[Path]:
    written = []
    features = render_feature_inventory(context)
    written.append(ensure_file(project_root / "FEATURES.md", features))
    written.append(ensure_file(project_root / "skilgen" / "delivery.py", render_delivery_module()))
    written.append(ensure_file(project_root / "skilgen" / "cli" / "main.py", render_cli_main()))
    for relative, content in render_init_files().items():
        written.append(ensure_file(project_root / relative, content))
    return written
