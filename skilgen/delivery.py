from __future__ import annotations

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
