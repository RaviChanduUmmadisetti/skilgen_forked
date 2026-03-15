from __future__ import annotations

import hashlib
import html
import re
import zipfile
from pathlib import Path

from skilgen.core.models import RequirementsContext


def extract_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as archive:
            xml = archive.read("word/document.xml").decode("utf-8")
        xml = re.sub(r"</w:p>", "\n", xml)
        xml = re.sub(r"<[^>]+>", "", xml)
        return html.unescape(xml)
    return path.read_text(encoding="utf-8")


def normalize_lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def detect_domains(lines: list[str]) -> dict[str, bool]:
    text = "\n".join(lines).lower()
    return {
        "requirements": True,
        "backend": any(
            word in text for word in ["backend", "api endpoint", "fastapi", "django", "express", "service", "endpoint"]
        ),
        "frontend": any(
            word in text for word in ["frontend", "ui route", "next.js", "react", "component", "route"]
        ),
    }


def summarize_requirements(lines: list[str], limit: int = 12) -> list[str]:
    interesting: list[str] = []
    for line in lines:
        lower = line.lower()
        if any(
            keyword in lower
            for keyword in [
                "product vision",
                "requirements",
                "phase",
                "endpoint",
                "feature",
                "skill",
                "frontend",
                "backend",
                "agent",
                "manifest",
            ]
        ):
            interesting.append(line)
        if len(interesting) == limit:
            break
    return interesting


def load_requirements(path: Path) -> RequirementsContext:
    text = extract_text(path)
    lines = normalize_lines(text)
    return RequirementsContext(
        requirements_path=path.resolve(),
        raw_text=text,
        lines=lines,
        domains=detect_domains(lines),
        source_hash=hashlib.sha256(text.encode("utf-8")).hexdigest(),
        summary=summarize_requirements(lines),
    )
