from __future__ import annotations

from pathlib import Path

from skilgen.deep_agents_core import run_deep_json
from skilgen.core.models import ProjectIntent
from skilgen.core.requirements import extract_project_intent, extract_text, normalize_lines


def parse_requirements_file_native(path: Path) -> ProjectIntent:
    return extract_project_intent(normalize_lines(extract_text(path)))


def parse_requirements_file(path: Path) -> ProjectIntent:
    resolved = path.resolve()
    text = extract_text(resolved)
    native_intent = extract_project_intent(normalize_lines(text))
    payload = run_deep_json(
        "requirements interpretation",
        (
            "Interpret the following requirements and return JSON with keys: "
            "features, domain_concepts, entities, endpoints, ui_flows. "
            "Each key must contain a short list of strings.\n\n"
        f"Requirements file: {resolved}\n"
            f"Content:\n{text}"
        ),
        lambda: {
            "features": native_intent.features,
            "domain_concepts": native_intent.domain_concepts,
            "entities": native_intent.entities,
            "endpoints": native_intent.endpoints,
            "ui_flows": native_intent.ui_flows,
        },
    )
    return ProjectIntent(
        features=[str(item) for item in payload.get("features", [])][:12],
        domain_concepts=[str(item) for item in payload.get("domain_concepts", [])][:12],
        entities=[str(item) for item in payload.get("entities", [])][:12],
        endpoints=[str(item) for item in payload.get("endpoints", [])][:12],
        ui_flows=[str(item) for item in payload.get("ui_flows", [])][:12],
    )
