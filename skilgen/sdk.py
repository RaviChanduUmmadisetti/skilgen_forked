from __future__ import annotations

from pathlib import Path

from skilgen.agents import build_import_graph, build_roadmap_plan, extract_features, fingerprint_project
from skilgen.agents.requirements_parser import parse_requirements_file
from skilgen.api.service import (
    analyze_payload,
    cancel_job_payload,
    create_deliver_job,
    job_status_payload,
    jobs_payload,
    preview_payload,
    resume_job_payload,
    report_payload,
    status_payload,
    validate_payload,
)
from skilgen.core.config import load_config, render_default_config
from skilgen.delivery import run_delivery, watch_delivery


def init_project(project_root: str | Path = ".") -> Path:
    root = Path(project_root).resolve()
    root.mkdir(parents=True, exist_ok=True)
    config_path = root / "skilgen.yml"
    if not config_path.exists():
        config_path.write_text(render_default_config(), encoding="utf-8")
    return config_path


def fingerprint_codebase(project_root: str | Path = ".") -> dict[str, object]:
    result = fingerprint_project(Path(project_root).resolve())
    return {
        "frontend": result.frontend.__dict__ if result.frontend else None,
        "backend": result.backend.__dict__ if result.backend else None,
        "test_framework": result.test_framework.__dict__ if result.test_framework else None,
        "build_tool": result.build_tool.__dict__ if result.build_tool else None,
    }


def map_codebase(project_root: str | Path = ".") -> dict[str, object]:
    return {"import_graph": build_import_graph(Path(project_root).resolve())}


def analyze_project(project_root: str | Path = ".", requirements: str | Path | None = None) -> dict[str, object]:
    resolved_requirements = Path(requirements).resolve() if requirements is not None else None
    return analyze_payload(Path(project_root).resolve(), resolved_requirements)


def parse_intent(requirements: str | Path) -> dict[str, object]:
    result = parse_requirements_file(Path(requirements).resolve())
    return {
        "features": result.features,
        "domain_concepts": result.domain_concepts,
        "entities": result.entities,
        "endpoints": result.endpoints,
        "ui_flows": result.ui_flows,
    }


def extract_feature_inventory(requirements: str | Path, project_root: str | Path = ".") -> dict[str, object]:
    features = extract_features(Path(requirements).resolve(), Path(project_root).resolve())
    return {"features": [feature.__dict__ for feature in features]}


def plan_project(requirements: str | Path, project_root: str | Path = ".") -> dict[str, object]:
    config = load_config(Path(project_root).resolve())
    plan = build_roadmap_plan(config, parse_requirements_file(Path(requirements).resolve()))
    return {"model": plan.model.__dict__, "steps": [step.__dict__ for step in plan.steps]}


def deliver_project(
    requirements: str | Path,
    project_root: str | Path = ".",
    *,
    targets: tuple[str, ...] = ("docs", "skills"),
    domains: tuple[str, ...] = (),
    dry_run: bool = False,
) -> list[Path]:
    return run_delivery(requirements, project_root, targets=targets, domains=domains, dry_run=dry_run)


def preview_project(
    requirements: str | Path,
    project_root: str | Path = ".",
    *,
    targets: tuple[str, ...] = ("docs", "skills"),
    domains: tuple[str, ...] = (),
) -> dict[str, object]:
    return preview_payload(requirements, project_root, targets=targets, domains=domains)


def update_project(
    requirements: str | Path,
    project_root: str | Path = ".",
    *,
    targets: tuple[str, ...] = ("docs", "skills"),
    domains: tuple[str, ...] = (),
    dry_run: bool = False,
) -> list[Path]:
    return run_delivery(requirements, project_root, targets=targets, domains=domains, dry_run=dry_run)


def watch_project(
    requirements: str | Path,
    project_root: str | Path = ".",
    *,
    targets: tuple[str, ...] = ("docs", "skills"),
    domains: tuple[str, ...] = (),
    interval_seconds: float = 2.0,
    cycles: int = 0,
    once: bool = False,
) -> list[list[Path]]:
    return watch_delivery(
        requirements,
        project_root,
        targets=targets,
        domains=domains,
        interval_seconds=interval_seconds,
        cycles=cycles,
        once=once,
    )


def project_status(project_root: str | Path = ".") -> dict[str, object]:
    return status_payload(Path(project_root).resolve())


def project_report(project_root: str | Path = ".") -> dict[str, object]:
    return report_payload(Path(project_root).resolve())


def validate_project_outputs(project_root: str | Path = ".") -> dict[str, object]:
    return validate_payload(Path(project_root).resolve())


def start_deliver_job(requirements: str | Path, project_root: str | Path = ".") -> dict[str, object]:
    return create_deliver_job(requirements, project_root)


def cancel_job(job_id: str, project_root: str | Path | None = None) -> dict[str, object]:
    return cancel_job_payload(job_id, Path(project_root).resolve() if project_root is not None else None)


def resume_job(job_id: str, project_root: str | Path | None = None) -> dict[str, object]:
    return resume_job_payload(job_id, Path(project_root).resolve() if project_root is not None else None)


def get_job_status(job_id: str, project_root: str | Path | None = None) -> dict[str, object]:
    return job_status_payload(job_id, Path(project_root).resolve() if project_root is not None else None)


def list_project_jobs(project_root: str | Path | None = None) -> dict[str, object]:
    return jobs_payload(Path(project_root).resolve() if project_root is not None else None)
