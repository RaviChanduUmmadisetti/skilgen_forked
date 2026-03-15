from __future__ import annotations

from pathlib import Path

from skilgen.core.models import ProjectIntent
from skilgen.core.requirements import extract_project_intent, extract_text, normalize_lines


def parse_requirements_file(path: Path) -> ProjectIntent:
    return extract_project_intent(normalize_lines(extract_text(path)))
