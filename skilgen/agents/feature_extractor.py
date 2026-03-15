from __future__ import annotations

from pathlib import Path

from skilgen.agents.requirements_parser import parse_requirements_file
from skilgen.core.models import FeatureRecord


def extract_features(requirements_path: Path, project_root: Path) -> list[FeatureRecord]:
    intent = parse_requirements_file(requirements_path)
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
