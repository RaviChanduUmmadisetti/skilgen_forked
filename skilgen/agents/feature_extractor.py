from __future__ import annotations

from pathlib import Path

from skilgen.agents.codebase_signals import analyze_codebase
from skilgen.agents.requirements_parser import parse_requirements_file, parse_requirements_file_native
from skilgen.deep_agents_core import run_deep_json
from skilgen.core.models import FeatureRecord


def extract_features_native(requirements_path: Path, project_root: Path) -> list[FeatureRecord]:
    intent = parse_requirements_file_native(requirements_path)
    signals = analyze_codebase(project_root)
    features: list[FeatureRecord] = [
        FeatureRecord(
            name="Requirements-driven scan",
            domain="requirements",
            location=requirements_path.name,
            description="Parse the requirements input and generate skills and project docs.",
            status="active",
            last_modified="current",
        ),
        FeatureRecord(
            name="Project folder analysis",
            domain="analysis",
            location=str(project_root.name or "."),
            description="Analyze the input folder and generate outputs into that same folder.",
            status="active",
            last_modified="current",
        ),
    ]

    for route in signals.backend_routes[:4]:
        features.append(
            FeatureRecord(
                name=f"Backend route: {route}",
                domain="backend",
                location=route,
                description="Detected route or handler implementation in the scanned codebase.",
                status="active",
                last_modified="current",
            )
        )

    for route in signals.frontend_routes[:4]:
        features.append(
            FeatureRecord(
                name=f"Frontend route: {route}",
                domain="frontend",
                location=route,
                description="Detected route or page implementation in the scanned codebase.",
                status="active",
                last_modified="current",
            )
        )

    for component in signals.components[:4]:
        features.append(
            FeatureRecord(
                name=f"Component: {component}",
                domain="frontend",
                location=component,
                description="Detected reusable UI component in the scanned codebase.",
                status="active",
                last_modified="current",
            )
        )

    for endpoint in intent.endpoints[:6]:
        features.append(
            FeatureRecord(
                name=endpoint[:80],
                domain="backend",
                location="requirements",
                description="Endpoint or route intent extracted from the requirements source.",
                status="planned",
                last_modified="current",
            )
        )

    for flow in intent.ui_flows[:6]:
        features.append(
            FeatureRecord(
                name=flow[:80],
                domain="frontend",
                location="requirements",
                description="User-facing flow extracted from the requirements source.",
                status="planned",
                last_modified="current",
            )
        )

    return features


def extract_features(requirements_path: Path, project_root: Path) -> list[FeatureRecord]:
    resolved_requirements = requirements_path.resolve()
    resolved_root = project_root.resolve()
    native_features = extract_features_native(resolved_requirements, resolved_root)
    signals = analyze_codebase(resolved_root)
    intent = parse_requirements_file(resolved_requirements)
    payload = run_deep_json(
        "feature model synthesis",
        (
            "Synthesize a feature model for Skilgen and return JSON with key features. "
            "features must be a list of objects with name, domain, location, description, status, last_modified.\n\n"
            f"Requirements path: {resolved_requirements}\n"
            f"Intent features: {intent.features}\n"
            f"Intent endpoints: {intent.endpoints}\n"
            f"Intent ui_flows: {intent.ui_flows}\n"
            f"Backend routes: {signals.backend_routes}\n"
            f"Frontend routes: {signals.frontend_routes}\n"
            f"Components: {signals.components}\n"
            f"Services: {signals.services}\n"
        ),
        lambda: {"features": [feature.__dict__ for feature in native_features]},
    )
    items = payload.get("features", [])
    features: list[FeatureRecord] = []
    for item in items:
        features.append(
            FeatureRecord(
                name=str(item.get("name", "Unnamed feature")),
                domain=str(item.get("domain", "requirements")),
                location=str(item.get("location", "requirements")),
                description=str(item.get("description", "")),
                status=str(item.get("status", "planned")),
                last_modified=str(item.get("last_modified", "current")),
            )
        )
    return features or native_features
