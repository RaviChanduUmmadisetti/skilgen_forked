from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class SkillSpec:
    path: str
    name: str
    domain: str
    sub_domain: str
    overview: str
    checks: list[str]
    patterns: list[tuple[str, list[str]]]
    how_to: list[str]
    references: list[str]


@dataclass(frozen=True)
class RequirementsContext:
    requirements_path: Path
    raw_text: str
    lines: list[str]
    domains: dict[str, bool]
    source_hash: str
    summary: list[str]


@dataclass
class DeliveryResult:
    generated_files: list[Path] = field(default_factory=list)
    test_command: str | None = None
    tests_passed: bool = False
    branch_name: str | None = None
