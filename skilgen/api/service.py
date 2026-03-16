from __future__ import annotations

from pathlib import Path
from typing import Callable

from skilgen.agents import analyze_codebase, build_import_graph, build_roadmap_plan, extract_features, fingerprint_project
from skilgen.agents.requirements_parser import parse_requirements_file
from skilgen.api.jobs import get_job, job_payload, list_jobs, request_cancel, submit_job
from skilgen.core.config import load_config
from skilgen.core.context import build_codebase_context
from skilgen.core.requirements import load_requirements
from skilgen.core.validation import validate_project
from skilgen.delivery import run_delivery


API_VERSION = "1.0"


def _with_api_meta(payload: dict[str, object]) -> dict[str, object]:
    return {"api_version": API_VERSION, **payload}


def health_payload() -> dict[str, object]:
    return _with_api_meta({"status": "ok", "service": "skilgen"})


def fingerprint_payload(project_root: str | Path) -> dict[str, object]:
    result = fingerprint_project(Path(project_root).resolve())
    return _with_api_meta({
        "frontend": result.frontend.__dict__ if result.frontend else None,
        "backend": result.backend.__dict__ if result.backend else None,
        "test_framework": result.test_framework.__dict__ if result.test_framework else None,
        "build_tool": result.build_tool.__dict__ if result.build_tool else None,
    })


def intent_payload(requirements: str | Path) -> dict[str, object]:
    result = parse_requirements_file(Path(requirements).resolve())
    return _with_api_meta({
        "features": result.features,
        "domain_concepts": result.domain_concepts,
        "entities": result.entities,
        "endpoints": result.endpoints,
        "ui_flows": result.ui_flows,
    })


def plan_payload(requirements: str | Path, project_root: str | Path) -> dict[str, object]:
    config = load_config(Path(project_root).resolve())
    plan = build_roadmap_plan(config, parse_requirements_file(Path(requirements).resolve()))
    return _with_api_meta({"model": plan.model.__dict__, "steps": [step.__dict__ for step in plan.steps]})


def analyze_payload(project_root: str | Path, requirements: str | Path | None = None) -> dict[str, object]:
    root = Path(project_root).resolve()
    fingerprint = fingerprint_project(root)
    signals = analyze_codebase(root)
    mapping = build_import_graph(root)
    payload: dict[str, object] = {
        "project_root": str(root),
        "framework_fingerprint": {
            "frontend": fingerprint.frontend.__dict__ if fingerprint.frontend else None,
            "backend": fingerprint.backend.__dict__ if fingerprint.backend else None,
            "test_framework": fingerprint.test_framework.__dict__ if fingerprint.test_framework else None,
            "build_tool": fingerprint.build_tool.__dict__ if fingerprint.build_tool else None,
        },
        "signals": signals.__dict__,
        "import_graph": mapping,
    }
    if requirements is not None:
        context = load_requirements(Path(requirements).resolve())
        codebase_context = build_codebase_context(root, context)
        payload["detected_domains"] = [record.__dict__ for record in codebase_context.detected_domains]
        payload["skill_tree"] = [node.__dict__ for node in codebase_context.skill_tree]
    return _with_api_meta(payload)


def deliver_payload(requirements: str | Path, project_root: str | Path) -> dict[str, object]:
    generated = run_delivery(Path(requirements).resolve(), Path(project_root).resolve())
    return _with_api_meta({"generated_files": [str(path) for path in generated]})


def preview_payload(
    requirements: str | Path,
    project_root: str | Path,
    *,
    targets: tuple[str, ...] = ("docs", "skills"),
    domains: tuple[str, ...] = (),
) -> dict[str, object]:
    root = Path(project_root).resolve()
    planned = run_delivery(Path(requirements).resolve(), root, targets=targets, domains=domains, dry_run=True)
    planned_strings = [str(path) for path in planned]
    existing = [path for path in planned if path.exists()]
    missing = [path for path in planned if not path.exists()]
    return _with_api_meta({
        "project_root": str(root),
        "planned_files": planned_strings,
        "existing_files": [str(path) for path in existing],
        "missing_files": [str(path) for path in missing],
        "targets": list(targets),
        "domains": list(domains),
    })


def create_deliver_job(requirements: str | Path, project_root: str | Path) -> dict[str, object]:
    resolved_requirements = str(Path(requirements).resolve())
    resolved_root = str(Path(project_root).resolve())

    def run_with_progress(report: Callable[[int, str], None]) -> dict[str, object]:
        report(25, "loading requirements")
        report(60, "generating outputs")
        result = deliver_payload(resolved_requirements, resolved_root)
        report(90, "finalizing")
        return result

    job = submit_job(
        "deliver",
        {"requirements": resolved_requirements, "project_root": resolved_root},
        run_with_progress,
    )
    return _with_api_meta(job_payload(job))


def cancel_job_payload(job_id: str, project_root: str | Path | None = None) -> dict[str, object]:
    job = request_cancel(job_id, project_root)
    if job is None:
        return _with_api_meta({"error": "not_found", "job_id": job_id})
    return _with_api_meta(job_payload(job))


def resume_job_payload(job_id: str, project_root: str | Path | None = None) -> dict[str, object]:
    job = get_job(job_id, project_root)
    if job is None:
        return _with_api_meta({"error": "not_found", "job_id": job_id})
    requirements = job.payload.get("requirements")
    resolved_root = job.payload.get("project_root")
    if job.job_type != "deliver" or not isinstance(requirements, str) or not isinstance(resolved_root, str):
        return _with_api_meta({"error": "unsupported_resume", "job_id": job_id})
    if job.status not in {"failed", "cancelled"}:
        return _with_api_meta({"error": "resume_not_allowed", "job_id": job_id, "status": job.status})
    return create_deliver_job(requirements, resolved_root)


def job_status_payload(job_id: str, project_root: str | Path | None = None) -> dict[str, object]:
    job = get_job(job_id, project_root)
    if job is None:
        return _with_api_meta({"error": "not_found", "job_id": job_id})
    return _with_api_meta(job_payload(job))


def jobs_payload(project_root: str | Path | None = None) -> dict[str, object]:
    return _with_api_meta({"jobs": [job_payload(job) for job in list_jobs(project_root)]})


def features_payload(requirements: str | Path, project_root: str | Path) -> dict[str, object]:
    features = extract_features(Path(requirements).resolve(), Path(project_root).resolve())
    return _with_api_meta({"features": [feature.__dict__ for feature in features]})


def map_payload(project_root: str | Path) -> dict[str, object]:
    return _with_api_meta({"import_graph": build_import_graph(Path(project_root).resolve())})


def status_payload(project_root: str | Path) -> dict[str, object]:
    root = Path(project_root).resolve()
    skills_root = root / "skills"
    skill_files = sorted(str(path.relative_to(root)) for path in skills_root.rglob("SKILL.md")) if skills_root.exists() else []
    summary_files = sorted(str(path.relative_to(root)) for path in skills_root.rglob("SUMMARY.md")) if skills_root.exists() else []
    return _with_api_meta({
        "project_root": str(root),
        "config_exists": (root / "skilgen.yml").exists(),
        "analysis_exists": (root / "ANALYSIS.md").exists(),
        "report_exists": (root / "REPORT.md").exists(),
        "traceability_exists": (root / "TRACEABILITY.md").exists(),
        "agents_exists": (root / "AGENTS.md").exists(),
        "features_exists": (root / "FEATURES.md").exists(),
        "graph_exists": (root / "skills" / "GRAPH.md").exists(),
        "manifest_exists": (root / "skills" / "MANIFEST.md").exists(),
        "skill_count": len(skill_files),
        "skill_files": skill_files,
        "summary_count": len(summary_files),
        "summary_files": summary_files,
    })


def report_payload(project_root: str | Path) -> dict[str, object]:
    root = Path(project_root).resolve()
    status = status_payload(root)
    signals = analyze_codebase(root)
    skill_domains = sorted({Path(path).parts[1] for path in status["skill_files"]}) if status["skill_files"] else []
    return _with_api_meta({
        "status": status,
        "domains": skill_domains,
        "signal_counts": {
            "backend_routes": len(signals.backend_routes),
            "frontend_routes": len(signals.frontend_routes),
            "components": len(signals.components),
            "services": len(signals.services),
            "tests": len(signals.tests),
            "data_models": len(signals.data_models),
            "persistence_layers": len(signals.persistence_layers),
            "background_jobs": len(signals.background_jobs),
            "auth_files": len(signals.auth_files),
            "state_files": len(signals.state_files),
            "design_system_files": len(signals.design_system_files),
        },
        "summary": f"Detected {status['skill_count']} skill files and {status['summary_count']} summary files across {len(skill_domains)} domains.",
    })


def validate_payload(project_root: str | Path) -> dict[str, object]:
    return _with_api_meta(validate_project(project_root))
