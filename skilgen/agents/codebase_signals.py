from __future__ import annotations

from pathlib import Path

from skilgen.core.models import CodebaseSignals


CODE_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
UI_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
IGNORED_PARTS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    ".next",
    ".idea",
    ".pytest_cache",
}


def _iter_code_files(project_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in project_root.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in CODE_EXTENSIONS:
            continue
        relative_parts = set(path.relative_to(project_root).parts)
        if relative_parts & IGNORED_PARTS:
            continue
        files.append(path)
    return sorted(files)


def _is_backend_route(relative_path: str, parts: tuple[str, ...], name: str) -> bool:
    lowered_parts = {part.lower() for part in parts}
    route_markers = {"api", "routes", "route", "controllers", "controller", "handlers", "handler"}
    return bool(lowered_parts & route_markers) or relative_path.startswith("app/api/") or "router" in name.lower()


def _is_frontend_route(relative_path: str, parts: tuple[str, ...], name: str) -> bool:
    lowered_parts = {part.lower() for part in parts}
    ui_route_markers = {"pages", "page", "routes", "route", "screens", "screen"}
    return (
        bool(lowered_parts & ui_route_markers)
        or relative_path.startswith("app/")
        or name.lower() in {"page.tsx", "page.jsx", "page.js", "page.ts"}
    )


def _is_component(parts: tuple[str, ...], stem: str) -> bool:
    lowered_parts = {part.lower() for part in parts}
    return "components" in lowered_parts or (stem[:1].isupper() and len(stem) > 1)


def _is_service(parts: tuple[str, ...], name: str) -> bool:
    lowered_parts = {part.lower() for part in parts}
    service_markers = {"services", "service", "usecases", "usecase", "domain"}
    return bool(lowered_parts & service_markers) or "service" in name.lower()


def _is_test(relative_path: str, stem: str) -> bool:
    lowered = relative_path.lower()
    return (
        "/tests/" in lowered
        or lowered.startswith("tests/")
        or stem.endswith(".test")
        or stem.endswith(".spec")
        or lowered.endswith("_test.py")
    )


def analyze_codebase(project_root: Path) -> CodebaseSignals:
    root = project_root.resolve()
    backend_routes: list[str] = []
    frontend_routes: list[str] = []
    components: list[str] = []
    services: list[str] = []
    tests: list[str] = []

    for path in _iter_code_files(root):
        relative_path = path.relative_to(root)
        relative = relative_path.as_posix()
        parts = tuple(relative_path.parts)
        name = path.name
        stem = path.stem

        if _is_test(relative, stem):
            tests.append(relative)
        if path.suffix.lower() in UI_EXTENSIONS and _is_frontend_route(relative, parts, name):
            frontend_routes.append(relative)
        if _is_backend_route(relative, parts, name):
            backend_routes.append(relative)
        if path.suffix.lower() in UI_EXTENSIONS and _is_component(parts, stem):
            components.append(relative)
        if _is_service(parts, name):
            services.append(relative)

    return CodebaseSignals(
        backend_routes=sorted(set(backend_routes)),
        frontend_routes=sorted(set(frontend_routes)),
        components=sorted(set(components)),
        services=sorted(set(services)),
        tests=sorted(set(tests)),
    )
