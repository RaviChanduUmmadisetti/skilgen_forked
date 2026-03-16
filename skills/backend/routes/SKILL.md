---
name: backend-routes
version: 0.1.0
domain: backend
sub_domain: routes
last_updated: 2026-03-16
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../SKILL.md
  - ../api/SKILL.md
  - ../testing/SKILL.md
  - ../services/SKILL.md
  - ../../requirements/SKILL.md
status: active
---

# Backend Routes Skill

## Overview
Code-aware guidance for backend routes and handlers already present in the scanned project.

## Check These Paths First
- {{project_root}}/backend/
- {{project_root}}/server/
- {{project_root}}/api/

## Patterns
### Detected route files
- Detected: `skilgen/api/__init__.py`
- Detected: `skilgen/api/jobs.py`
- Detected: `skilgen/api/server.py`
- Detected: `skilgen/api/service.py`
### Route extension pattern
- Extend the closest existing route or controller area before creating a new top-level folder.
- Keep request parsing at the edge and move business logic into services.

## How-To
1. Start with the closest existing route file from the detected list.
2. Trace the handler to the service or use-case layer before making changes.
3. Add endpoint tests for every touched success and failure path.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `backend/routes`
- Read `../../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../SKILL.md
- ../api/SKILL.md
- ../testing/SKILL.md
- ../services/SKILL.md
- ../../requirements/SKILL.md
