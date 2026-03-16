# Traceability

This file maps requirements and detected code evidence to the generated Skilgen outputs.

## Requirements Source
- Source file: `Skilgen_PRD_v2.docx`
- Source hash: `9f6255dc343e`

## Intent To Output Mapping
### Endpoints
- Intent: Identifies: frontend framework (React, Vue, Angular, Next.js, Svelte), backend framework (FastAPI, Django, Express, NestJS, Spring Boot, Flask), ORM, state management, test framework, build tools. Confidence score per detection.
  Domain: `backend`
  Evidence: `skilgen/api/__init__.py`, `skilgen/api/jobs.py`, `skilgen/api/server.py`, `skilgen/api/service.py`
  Generated output: `skills/backend/SKILL.md`, `skills/backend/api/SKILL.md`, `FEATURES.md`
- Intent: Builds component relationship graph from static AST analysis. Maps: component imports, service-to-repository calls, API endpoints to service methods, domain entity references, frontend route to component mappings.
  Domain: `backend`
  Evidence: `skilgen/api/__init__.py`, `skilgen/api/jobs.py`, `skilgen/api/server.py`, `skilgen/api/service.py`
  Generated output: `skills/backend/SKILL.md`, `skills/backend/api/SKILL.md`, `FEATURES.md`
- Intent: Extracts existing features: route definitions, UI routes, exported functions, class names, test describe blocks. Groups by domain. Raw material for FEATURES.md.
  Domain: `backend`
  Evidence: `skilgen/api/__init__.py`, `skilgen/api/jobs.py`, `skilgen/api/server.py`, `skilgen/api/service.py`
  Generated output: `skills/backend/SKILL.md`, `skills/backend/api/SKILL.md`, `FEATURES.md`
- Intent: Mode 2 input. Parses Markdown PRD or spec file. Extracts: feature list, domain concepts, entity names, described endpoints, UI flows. Produces ProjectIntent for generating a skills scaffold before code exists.
  Domain: `backend`
  Evidence: `skilgen/api/__init__.py`, `skilgen/api/jobs.py`, `skilgen/api/server.py`, `skilgen/api/service.py`
  Generated output: `skills/backend/SKILL.md`, `skills/backend/api/SKILL.md`, `FEATURES.md`
- Intent: Per domain: 'How to add a new API endpoint', 'How to add a new component', etc. Steps derived from analysing existing implementations — not generic advice.
  Domain: `backend`
  Evidence: `skilgen/api/__init__.py`, `skilgen/api/jobs.py`, `skilgen/api/server.py`, `skilgen/api/service.py`
  Generated output: `skills/backend/SKILL.md`, `skills/backend/api/SKILL.md`, `FEATURES.md`
- Intent: Columns: Feature Name, Domain, Location (file:line), Description, Status (active | deprecated | partial), Last Modified. Every API endpoint, UI route, and major service method captured.
  Domain: `backend`
  Evidence: `skilgen/api/__init__.py`, `skilgen/api/jobs.py`, `skilgen/api/server.py`, `skilgen/api/service.py`
  Generated output: `skills/backend/SKILL.md`, `skills/backend/api/SKILL.md`, `FEATURES.md`

### UI Flows
- Intent: Dashboard, teams, skill tracking
  Domain: `frontend`
  Evidence: requirements-driven only
  Generated output: `skills/frontend/SKILL.md`, `skills/frontend/components/SKILL.md`, `FEATURES.md`
- Intent: Define exact sections every generated AGENTS.md must contain: Project Overview, Architecture Summary, Domain Map, Patterns & Conventions, Key Files Reference, How to Add a Feature, How to Add a Component, Things to Never Do, Skill Tree Reference. This contract is what all downstream generators produce against.
  Domain: `frontend`
  Evidence: requirements-driven only
  Generated output: `skills/frontend/SKILL.md`, `skills/frontend/components/SKILL.md`, `FEATURES.md`
- Intent: Full representation of the analysed codebase. File tree, detected domains, patterns per domain, component relationship graph, dependency map, framework fingerprints.
  Domain: `frontend`
  Evidence: requirements-driven only
  Generated output: `skills/frontend/SKILL.md`, `skills/frontend/components/SKILL.md`, `FEATURES.md`
- Intent: Runs per domain. Detects: component patterns, design patterns (repository, service layer, factory, middleware), file organisation conventions, import path conventions, error handling patterns, test patterns.
  Domain: `frontend`
  Evidence: requirements-driven only
  Generated output: `skills/frontend/SKILL.md`, `skills/frontend/components/SKILL.md`, `FEATURES.md`
- Intent: Builds component relationship graph from static AST analysis. Maps: component imports, service-to-repository calls, API endpoints to service methods, domain entity references, frontend route to component mappings.
  Domain: `frontend`
  Evidence: requirements-driven only
  Generated output: `skills/frontend/SKILL.md`, `skills/frontend/components/SKILL.md`, `FEATURES.md`
- Intent: Extracts existing features: route definitions, UI routes, exported functions, class names, test describe blocks. Groups by domain. Raw material for FEATURES.md.
  Domain: `frontend`
  Evidence: requirements-driven only
  Generated output: `skills/frontend/SKILL.md`, `skills/frontend/components/SKILL.md`, `FEATURES.md`

### Feature Planning
- Intent: Skilgen is a CLI, SDK, and commercial platform that takes any codebase or requirements file and generates a living, versioned folder of skill files — AGENTS.md, FEATURES.md, and a structured skills/ tree — that any AI coding agent (Claude Code, Codex, Cursor, Windsurf) can consume instantly. Skills auto-update when code changes. Every skill has a full lifecycle: generated, refined, updated, deprecated, versioned, and rolled back.
  Domain: `operations`
  Evidence: `skilgen/api/jobs.py`, `tests/test_jobs.py`, `tests/test_api_smoke.py`, `tests/test_cli.py`
  Generated output: `skills/roadmap/SKILL.md`, `skills/GRAPH.md`, `REPORT.md`
- Intent: PHASE OVERVIEW
  Domain: `operations`
  Evidence: `skilgen/api/jobs.py`, `tests/test_jobs.py`, `tests/test_api_smoke.py`, `tests/test_cli.py`
  Generated output: `skills/roadmap/SKILL.md`, `skills/GRAPH.md`, `REPORT.md`
- Intent: Phase
  Domain: `operations`
  Evidence: `skilgen/api/jobs.py`, `tests/test_jobs.py`, `tests/test_api_smoke.py`, `tests/test_cli.py`
  Generated output: `skills/roadmap/SKILL.md`, `skills/GRAPH.md`, `REPORT.md`
- Intent: Phase 0
  Domain: `operations`
  Evidence: `skilgen/api/jobs.py`, `tests/test_jobs.py`, `tests/test_api_smoke.py`, `tests/test_cli.py`
  Generated output: `skills/roadmap/SKILL.md`, `skills/GRAPH.md`, `REPORT.md`
- Intent: Phase 1
  Domain: `operations`
  Evidence: `skilgen/api/jobs.py`, `tests/test_jobs.py`, `tests/test_api_smoke.py`, `tests/test_cli.py`
  Generated output: `skills/roadmap/SKILL.md`, `skills/GRAPH.md`, `REPORT.md`
- Intent: Phase 2
  Domain: `operations`
  Evidence: `skilgen/api/jobs.py`, `tests/test_jobs.py`, `tests/test_api_smoke.py`, `tests/test_cli.py`
  Generated output: `skills/roadmap/SKILL.md`, `skills/GRAPH.md`, `REPORT.md`

## Domain Evidence

### requirements
- Key files: `Skilgen_PRD_v2.docx`
- Key patterns: requirements-first generation, skill scaffolding
- Sub-domains: planning

### backend
- Key files: `scripts/autoresearch_delivery_loop.py`, `skills/backend/SKILL.md`
- Key patterns: endpoint quality gate, service boundaries
- Sub-domains: api, testing

### frontend
- Key files: `skills/frontend/SKILL.md`
- Key patterns: route-driven structure, shared components
- Sub-domains: components

### roadmap
- Key files: `skills/roadmap/SKILL.md`
- Key patterns: phase-based delivery, plan persistence
- Sub-domains: phase-0, phase-1, phase-2, phase-3

## Generated Outputs
- `ANALYSIS.md` for full machine-readable project analysis
- `FEATURES.md` for detected and planned feature inventory
- `REPORT.md` for human-readable summary
- `skills/MANIFEST.md` and `skills/GRAPH.md` for skill discovery
- `skills/<domain>/SKILL.md` for domain-specific execution guidance
