---
name: frontend
version: 0.1.0
domain: frontend
sub_domain: platform
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../requirements/SKILL.md
  - ./components/SKILL.md
  - ../roadmap/SKILL.md
status: active
---

# Frontend Skill

## Overview
Parent skill for user-facing work, routes, flows, and scalable UI structure.

## Check These Paths First
- {{project_root}}/frontend/
- {{project_root}}/web/
- {{project_root}}/src/

## Patterns
### Scalable frontend structure
- Group UI by feature or route domain once the app grows.
- Keep shared components distinct from route-specific composition.
### Requirements traceability
- Map screens and flows back to the requirements skill before implementation.

## How-To
1. Start from the relevant requirement or user flow.
2. Identify the route, page, components, and data dependencies.
3. Update child skills when a reusable UI pattern appears.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `frontend/platform`
- Read `../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../requirements/SKILL.md
- ./components/SKILL.md
- ../roadmap/SKILL.md
