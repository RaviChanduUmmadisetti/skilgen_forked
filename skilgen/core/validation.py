from __future__ import annotations

from pathlib import Path


def validate_project(project_root: str | Path) -> dict[str, object]:
    root = Path(project_root).resolve()
    errors: list[str] = []
    manifest = root / "skills" / "MANIFEST.md"
    if not manifest.exists():
        errors.append("skills/MANIFEST.md is missing")

    if (root / "skills").exists():
        for skill in (root / "skills").rglob("SKILL.md"):
            lines = skill.read_text(encoding="utf-8").splitlines()
            in_refs = False
            for line in lines:
                stripped = line.strip()
                if stripped == "references:":
                    in_refs = True
                    continue
                if in_refs and stripped.startswith("- "):
                    target = (skill.parent / stripped[2:].strip()).resolve()
                    if not target.exists():
                        errors.append(f"Missing reference from {skill.relative_to(root)} to {stripped[2:].strip()}")
                elif in_refs and stripped and not stripped.startswith("- "):
                    in_refs = False

    return {"valid": not errors, "errors": errors}
