from __future__ import annotations

from pathlib import Path

from skilgen.agents.framework_fingerprint import fingerprint_project
from skilgen.core.models import CodebaseContext, DomainRecord, RequirementsContext, SkillTreeNode


def _build_file_tree(project_root: Path) -> list[str]:
    return sorted(
        path.relative_to(project_root).as_posix()
        for path in project_root.rglob("*")
        if path.is_file() and ".git/" not in path.as_posix()
    )


def _domain_records(requirements: RequirementsContext) -> list[DomainRecord]:
    records: list[DomainRecord] = [
        DomainRecord(
            name="requirements",
            confidence=0.99,
            key_files=[requirements.requirements_path.name],
            key_patterns=["requirements-first generation", "skill scaffolding"],
            sub_domains=["planning"],
        )
    ]
    if requirements.domains.get("backend"):
        records.append(
            DomainRecord(
                name="backend",
                confidence=0.8,
                key_files=["scripts/autoresearch_delivery_loop.py", "skills/backend/SKILL.md"],
                key_patterns=["endpoint quality gate", "service boundaries"],
                sub_domains=["api", "testing"],
            )
        )
    if requirements.domains.get("frontend"):
        records.append(
            DomainRecord(
                name="frontend",
                confidence=0.8,
                key_files=["skills/frontend/SKILL.md"],
                key_patterns=["route-driven structure", "shared components"],
                sub_domains=["components"],
            )
        )
    records.append(
        DomainRecord(
            name="langchain",
            confidence=0.85,
            key_files=["skills/langchain/SKILL.md", "skills/langchain/deep-agents/SKILL.md"],
            key_patterns=["deep agents", "orchestrator and workers"],
            sub_domains=["deep-agents"],
        )
    )
    return records


def _skill_tree() -> list[SkillTreeNode]:
    return [
        SkillTreeNode(
            path="skills/requirements/SKILL.md",
            domain="requirements",
            parent_skill=None,
            child_skills=[],
            cross_references=["skills/backend/SKILL.md", "skills/frontend/SKILL.md", "skills/langchain/SKILL.md"],
        ),
        SkillTreeNode(
            path="skills/backend/SKILL.md",
            domain="backend",
            parent_skill=None,
            child_skills=["skills/backend/api/SKILL.md", "skills/backend/testing/SKILL.md"],
            cross_references=["skills/requirements/SKILL.md", "skills/langchain/deep-agents/SKILL.md"],
        ),
        SkillTreeNode(
            path="skills/frontend/SKILL.md",
            domain="frontend",
            parent_skill=None,
            child_skills=["skills/frontend/components/SKILL.md"],
            cross_references=["skills/requirements/SKILL.md", "skills/langchain/SKILL.md"],
        ),
        SkillTreeNode(
            path="skills/langchain/SKILL.md",
            domain="langchain",
            parent_skill=None,
            child_skills=["skills/langchain/deep-agents/SKILL.md"],
            cross_references=["skills/requirements/SKILL.md"],
        ),
    ]


def build_codebase_context(project_root: Path, requirements: RequirementsContext) -> CodebaseContext:
    return CodebaseContext(
        project_root=project_root.resolve(),
        file_tree=_build_file_tree(project_root.resolve()),
        detected_domains=_domain_records(requirements),
        dependency_map={"skills": ["requirements", "backend", "frontend", "langchain"]},
        framework_fingerprint=fingerprint_project(project_root.resolve()),
        skill_tree=_skill_tree(),
    )
