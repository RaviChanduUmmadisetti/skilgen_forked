from __future__ import annotations

from datetime import date
from pathlib import Path

from skilgen.agents.requirements_parser import parse_requirements_file
from skilgen.agents.roadmap_planner import build_roadmap_plan
from skilgen.core.config import load_config
from skilgen.core.models import RequirementsContext, SkillSpec


TODAY = date.today().isoformat()


def build_skill_specs(domains: dict[str, bool], output_dir: Path, requirements_path: Path) -> list[SkillSpec]:
    specs = [
        SkillSpec(
            path="requirements/SKILL.md",
            name="requirements",
            domain="requirements",
            sub_domain="planning",
            overview="Start here when the repo is being shaped from a PRD, spec, or feature brief.",
            checks=["{{project_root}}/docs/", "{{project_root}}/skills/", "{{project_root}}/scripts/", "{{requirements_path}}"],
            patterns=[
                (
                    "Requirements-first generation",
                    [
                        "Extract domains, endpoints, flows, and constraints before creating implementation guidance.",
                        "Keep the skill tree aligned to the product intent, then refine it as real code appears.",
                    ],
                ),
                (
                    "Dynamic pathing",
                    [
                        "Use `{{project_root}}` and `{{skill_dir}}` placeholders instead of machine-specific paths.",
                        "Keep references relative to the current `SKILL.md` file.",
                    ],
                ),
            ],
            how_to=[
                "Read the latest requirements source.",
                "List major implementation domains.",
                "Create or update parent and child skills.",
                "Refresh the manifest so agents can discover the tree.",
            ],
            references=["../backend/SKILL.md", "../frontend/SKILL.md", "../langchain/SKILL.md", "../roadmap/SKILL.md"],
        )
    ]

    if domains.get("backend"):
        specs.extend(
            [
                SkillSpec(
                    path="backend/SKILL.md",
                    name="backend",
                    domain="backend",
                    sub_domain="platform",
                    overview="Parent skill for server-side work, with an emphasis on scalable service boundaries.",
                    checks=["{{project_root}}/backend/", "{{project_root}}/server/", "{{project_root}}/api/"],
                    patterns=[
                        (
                            "Scalable backend structure",
                            [
                                "Keep handlers thin and push business logic into services or use-case modules.",
                                "Separate transport, domain logic, and persistence so growth stays manageable.",
                            ],
                        ),
                        (
                            "Endpoint quality gate",
                            [
                                "Every new backend feature must test all affected endpoints.",
                                "Cover success and failure paths for each touched route.",
                            ],
                        ),
                    ],
                    how_to=[
                        "Confirm the feature in the requirements skill.",
                        "Identify endpoints, services, data changes, and integrations.",
                        "Implement the smallest backend slice that satisfies the requirement.",
                        "Add endpoint coverage before marking the feature complete.",
                    ],
                    references=["../requirements/SKILL.md", "./api/SKILL.md", "./testing/SKILL.md", "../roadmap/SKILL.md"],
                ),
                SkillSpec(
                    path="backend/api/SKILL.md",
                    name="backend-api",
                    domain="backend",
                    sub_domain="api",
                    overview="Focused guidance for defining or changing API endpoints.",
                    checks=["{{project_root}}/backend/api/", "{{project_root}}/server/routes/", "{{project_root}}/tests/"],
                    patterns=[
                        (
                            "Endpoint lifecycle",
                            [
                                "Define the request contract, validate inputs, delegate to services, and map stable responses.",
                                "Keep endpoint behavior easy to test and document.",
                            ],
                        )
                    ],
                    how_to=[
                        "List all endpoints created or changed by the feature.",
                        "Define request and response contracts.",
                        "Implement the route or controller layer.",
                        "Add tests for every impacted endpoint.",
                    ],
                    references=["../SKILL.md", "../testing/SKILL.md", "../../requirements/SKILL.md"],
                ),
                SkillSpec(
                    path="backend/testing/SKILL.md",
                    name="backend-testing",
                    domain="backend",
                    sub_domain="testing",
                    overview="Verification rules for backend work, especially endpoint coverage.",
                    checks=["{{project_root}}/tests/", "{{project_root}}/backend/tests/", "{{project_root}}/server/tests/"],
                    patterns=[
                        (
                            "Endpoint-first verification",
                            [
                                "Build a checklist from changed routes, not only changed files.",
                                "Test happy paths and failure modes for each impacted endpoint.",
                            ],
                        )
                    ],
                    how_to=[
                        "Enumerate every endpoint touched by the feature.",
                        "Add or update tests for success and failure cases.",
                        "Run the relevant test suite before closing the work.",
                    ],
                    references=["../SKILL.md", "../api/SKILL.md"],
                ),
            ]
        )

    if domains.get("frontend"):
        specs.extend(
            [
                SkillSpec(
                    path="frontend/SKILL.md",
                    name="frontend",
                    domain="frontend",
                    sub_domain="platform",
                    overview="Parent skill for user-facing work, routes, flows, and scalable UI structure.",
                    checks=["{{project_root}}/frontend/", "{{project_root}}/web/", "{{project_root}}/src/"],
                    patterns=[
                        (
                            "Scalable frontend structure",
                            [
                                "Group UI by feature or route domain once the app grows.",
                                "Keep shared components distinct from route-specific composition.",
                            ],
                        ),
                        ("Requirements traceability", ["Map screens and flows back to the requirements skill before implementation."]),
                    ],
                    how_to=[
                        "Start from the relevant requirement or user flow.",
                        "Identify the route, page, components, and data dependencies.",
                        "Update child skills when a reusable UI pattern appears.",
                    ],
                    references=["../requirements/SKILL.md", "./components/SKILL.md", "../roadmap/SKILL.md"],
                ),
                SkillSpec(
                    path="frontend/components/SKILL.md",
                    name="frontend-components",
                    domain="frontend",
                    sub_domain="components",
                    overview="Guidance for reusable components and UI composition.",
                    checks=[
                        "{{project_root}}/frontend/components/",
                        "{{project_root}}/src/components/",
                        "{{project_root}}/app/components/",
                    ],
                    patterns=[
                        (
                            "Dynamic location awareness",
                            [
                                "Resolve the nearest existing component folder before creating a new one.",
                                "Avoid hard-coded paths copied from another repo.",
                            ],
                        )
                    ],
                    how_to=[
                        "Find the nearest existing feature or shared component folder.",
                        "Match naming and export conventions for that area.",
                        "Add tests or story coverage if the project uses them.",
                    ],
                    references=["../SKILL.md", "../../requirements/SKILL.md"],
                ),
            ]
        )
    specs.extend(
        [
            SkillSpec(
                path="langchain/SKILL.md",
                name="langchain",
                domain="langchain",
                sub_domain="platform",
                overview="Parent skill for LangChain, LangGraph, and Deep Agents decisions in this project.",
                checks=[
                    "{{project_root}}/skilgen/agents/",
                    "{{project_root}}/skilgen/core/",
                    "{{project_root}}/maintainers/",
                    "{{project_root}}/skills/langchain/",
                ],
                patterns=[
                    (
                        "Deep Agents as the primary orchestration model",
                        [
                            "Prefer a planner-plus-subagent structure for repo analysis and generation tasks.",
                            "Keep orchestration separate from parsing, generation, and delivery utilities.",
                        ],
                    ),
                    (
                        "Local skill plus upstream reference model",
                        [
                            "Keep repo policy in local skills and link upstream LangChain skills for reusable implementation guidance.",
                        ],
                    ),
                ],
                how_to=[
                    "Start here for agent design, orchestration, memory, persistence, or middleware work.",
                    "Open the Deep Agents child skill for implementation details.",
                    "Use upstream LangChain skill references when deciding framework shape or package dependencies.",
                ],
                references=["../requirements/SKILL.md", "./deep-agents/SKILL.md", "../roadmap/SKILL.md"],
            ),
            SkillSpec(
                path="langchain/deep-agents/SKILL.md",
                name="langchain-deep-agents",
                domain="langchain",
                sub_domain="deep-agents",
                overview="Use this skill when building the analysis engine, generator orchestration, or autonomous delivery loop.",
                checks=[
                    "{{project_root}}/skilgen/",
                    "{{project_root}}/skilgen/agents/",
                    "{{project_root}}/maintainers/autoresearch_delivery_loop.py",
                    "{{project_root}}/docs/",
                ],
                patterns=[
                    (
                        "Orchestrator plus targeted workers",
                        [
                            "Keep a top-level orchestrator for planning, progress, and final result assembly.",
                            "Delegate requirements parsing, skill generation, testing, and framework detection to focused workers.",
                        ],
                    ),
                    (
                        "Persistence and human-in-the-loop checkpoints",
                        [
                            "Persist intermediate artifacts so runs are inspectable.",
                            "Add explicit approvals before pushing branches or opening PRs.",
                        ],
                    ),
                ],
                how_to=[
                    "Produce a structured context object from the requirements source.",
                    "Plan domains, skills, docs, and code artifacts before writing files.",
                    "Run tests before any git delivery step.",
                    "Only branch, push, or open a PR after validation passes.",
                ],
                references=["../SKILL.md", "../../backend/SKILL.md", "../../requirements/SKILL.md"],
            ),
        ]
    )
    project_root = output_dir.parent
    plan = build_roadmap_plan(load_config(project_root), parse_requirements_file(requirements_path))
    phase_paths: list[str] = []
    seen_phases: set[str] = set()
    for step in plan.steps:
        phase_dir = f"roadmap/{step.phase}"
        if step.phase in seen_phases:
            continue
        seen_phases.add(step.phase)
        phase_paths.append(f"./{step.phase}/SKILL.md")
        specs.append(
            SkillSpec(
                path=f"{phase_dir}/SKILL.md",
                name=f"roadmap-{step.phase}",
                domain="roadmap",
                sub_domain=step.phase,
                overview=f"Roadmap guidance for {step.title}.",
                checks=["{{project_root}}/README.md", "{{project_root}}/FEATURES.md", "{{project_root}}/skills/roadmap/"],
                patterns=[
                    ("Roadmap step", [step.description]),
                    ("Status tracking", [f"Current status: {step.status}."]),
                ],
                how_to=[
                    "Read the current step description.",
                    "Use the phase status to decide whether the work is in progress or pending.",
                    "Reflect completed work back into the roadmap tree.",
                ],
                references=["../SKILL.md", "../../requirements/SKILL.md"],
            )
        )

    specs.append(
        SkillSpec(
            path="roadmap/SKILL.md",
            name="roadmap",
            domain="roadmap",
            sub_domain="plan",
            overview="Parent roadmap skill for the product phases and implementation sequence.",
            checks=["{{project_root}}/README.md", "{{project_root}}/FEATURES.md", "{{project_root}}/skills/roadmap/"],
            patterns=[
                ("Phase-based delivery", ["Organize work by roadmap phase and keep each phase discoverable as a child skill."]),
                ("Plan persistence", ["Persist the roadmap as generated skills, not only as transient CLI output."]),
            ],
            how_to=[
                "Start here to understand the overall implementation sequence.",
                "Open the child phase skills for current and upcoming work.",
                "Update statuses as the roadmap advances.",
            ],
            references=["../requirements/SKILL.md", *phase_paths],
        )
    )
    return specs


def render_skill(spec: SkillSpec, source_hash: str) -> str:
    pattern_sections = []
    for title, bullets in spec.patterns:
        block = [f"### {title}"]
        block.extend(f"- {item}" for item in bullets)
        pattern_sections.append("\n".join(block))

    sections = [
        "---",
        f"name: {spec.name}",
        "version: 0.1.0",
        f"domain: {spec.domain}",
        f"sub_domain: {spec.sub_domain}",
        f"last_updated: {TODAY}",
        "triggered_by: requirements_pipeline",
        f"source_hash: {source_hash}",
        "references:",
        *[f"  - {item}" for item in spec.references],
        "status: active",
        "---",
        "",
        f"# {spec.name.replace('-', ' ').title()} Skill",
        "",
        "## Overview",
        spec.overview,
        "",
        "## Check These Paths First",
        *[f"- {item}" for item in spec.checks],
        "",
        "## Patterns",
        "\n".join(pattern_sections),
        "",
        "## How-To",
        *[f"{index}. {step}" for index, step in enumerate(spec.how_to, start=1)],
        "",
        "## References",
        *[f"- {item}" for item in spec.references],
        "",
    ]
    return "\n".join(sections)


def render_manifest(specs: list[SkillSpec], source_hash: str) -> str:
    unique_specs: list[SkillSpec] = []
    seen_paths: set[str] = set()
    for spec in specs:
        if spec.path in seen_paths:
            continue
        seen_paths.add(spec.path)
        unique_specs.append(spec)
    lines = [
        "# Skill Manifest",
        "",
        "This manifest is the entry point for agents discovering the skill tree.",
        "",
        "| Skill Path | Version | Domain | Last Updated | Triggered By | Source Hash |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for spec in unique_specs:
        lines.append(
            f"| `{spec.path}` | `0.1.0` | `{spec.domain}` | `{TODAY}` | `requirements_pipeline` | `{source_hash}` |"
        )
    lines.append("")
    return "\n".join(lines)


def render_summary(context: RequirementsContext) -> str:
    lines = ["# Requirements Summary", ""]
    if context.summary:
        lines.extend(f"- {line}" for line in context.summary)
    else:
        lines.append("- No major summary lines were extracted.")
    lines.append("")
    return "\n".join(lines)


def write_skills(context: RequirementsContext, output_dir: Path) -> list[Path]:
    specs = build_skill_specs(context.domains, output_dir, context.requirements_path)
    written: list[Path] = []
    for spec in specs:
        target = output_dir / spec.path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render_skill(spec, context.source_hash), encoding="utf-8")
        written.append(target)

    manifest = output_dir / "MANIFEST.md"
    manifest.write_text(render_manifest(specs, context.source_hash), encoding="utf-8")
    written.append(manifest)

    summary = output_dir / "requirements" / "SUMMARY.md"
    summary.parent.mkdir(parents=True, exist_ok=True)
    summary.write_text(render_summary(context), encoding="utf-8")
    written.append(summary)
    return written
