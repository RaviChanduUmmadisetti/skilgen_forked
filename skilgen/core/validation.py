from __future__ import annotations

from pathlib import Path


def _parse_references(skill: Path) -> list[str]:
    references: list[str] = []
    lines = skill.read_text(encoding="utf-8").splitlines()
    in_refs = False
    for line in lines:
        stripped = line.strip()
        if stripped == "references:":
            in_refs = True
            continue
        if in_refs and stripped.startswith("- "):
            references.append(stripped[2:].strip())
        elif in_refs and stripped and not stripped.startswith("- "):
            in_refs = False
    return references


def _needs_bidirectional_check(root: Path, source: Path, target: Path) -> bool:
    try:
        source_parts = source.relative_to(root).parts
        target_parts = target.relative_to(root).parts
    except ValueError:
        return False
    if len(source_parts) < 3 or len(target_parts) < 3:
        return False
    if source_parts[0] != "skills" or target_parts[0] != "skills":
        return False
    source_domain = source_parts[1]
    target_domain = target_parts[1]
    if source_domain != target_domain:
        return False
    return True


def validate_project(project_root: str | Path) -> dict[str, object]:
    root = Path(project_root).resolve()
    errors: list[str] = []
    manifest = root / "skills" / "MANIFEST.md"
    if not manifest.exists():
        errors.append("skills/MANIFEST.md is missing")
    if not (root / "skills" / "GRAPH.md").exists():
        errors.append("skills/GRAPH.md is missing")

    resolved_refs: dict[Path, set[Path]] = {}
    if (root / "skills").exists():
        for skill in (root / "skills").rglob("SKILL.md"):
            refs: set[Path] = set()
            for reference in _parse_references(skill):
                target = (skill.parent / reference).resolve()
                refs.add(target)
                if not target.exists():
                    errors.append(f"Missing reference from {skill.relative_to(root)} to {reference}")
            resolved_refs[skill.resolve()] = refs

    for skill, targets in resolved_refs.items():
        for target in targets:
            if target.name != "SKILL.md" or target not in resolved_refs:
                continue
            if not _needs_bidirectional_check(root, skill, target):
                continue
            if skill not in resolved_refs[target]:
                errors.append(
                    f"Missing bidirectional reference between {skill.relative_to(root)} and {target.relative_to(root)}"
                )

    return {"valid": not errors, "errors": errors}
