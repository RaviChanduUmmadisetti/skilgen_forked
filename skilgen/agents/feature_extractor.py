from __future__ import annotations

from pathlib import Path

from skilgen.agents.codebase_signals import analyze_codebase
from skilgen.agents.requirements_parser import parse_requirements_file
from skilgen.core.models import FeatureRecord


def extract_features(requirements_path: Path, project_root: Path) -> list[FeatureRecord]:
    intent = parse_requirements_file(requirements_path)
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
