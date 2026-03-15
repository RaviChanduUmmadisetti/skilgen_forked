from __future__ import annotations

from skilgen.agents.model_registry import resolve_model_settings
from skilgen.core.models import PlanStep, ProjectIntent, RoadmapPlan, SkilgenConfig


def build_roadmap_plan(config: SkilgenConfig, intent: ProjectIntent) -> RoadmapPlan:
    model = resolve_model_settings(config)
    steps = [
        PlanStep(
            phase="phase-0",
            title="Lock contracts and output formats",
            description="Stabilize AGENTS.md, SKILL.md, MANIFEST.md, FEATURES.md, and config contracts.",
            status="completed",
        ),
        PlanStep(
            phase="phase-1",
            title="Strengthen analysis agents",
            description="Expand framework fingerprinting, requirements parsing, and codebase context generation.",
            status="completed",
        ),
        PlanStep(
            phase="phase-2",
            title="Generate richer skills from code and intent",
            description="Use project intent and codebase analysis to produce deeper, bidirectionally linked skills.",
            status="completed",
        ),
        PlanStep(
            phase="phase-3",
            title="Complete CLI and SDK ergonomics",
            description="Finish install, scan, validate, status, report, and watch flows with clear outputs.",
            status="pending",
        ),
    ]
    if intent.endpoints:
        steps.append(
            PlanStep(
                phase="phase-2",
                title="Add endpoint-aware feature extraction",
                description="Extract and track API endpoints, route mappings, and endpoint coverage expectations.",
                status="completed",
            )
        )
    if intent.ui_flows:
        steps.append(
            PlanStep(
                phase="phase-2",
                title="Add UI flow and route extraction",
                description="Track UI routes, page composition, and frontend flow coverage from requirements and code.",
                status="completed",
            )
        )
    return RoadmapPlan(model=model, steps=steps)
