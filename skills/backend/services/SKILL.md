---
name: backend-services
version: 0.1.0
domain: backend
sub_domain: services
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../SKILL.md
  - ../api/SKILL.md
  - ../testing/SKILL.md
  - ../routes/SKILL.md
  - ../../requirements/SKILL.md
status: active
---

# Backend Services Skill

## Overview
Code-aware guidance for service and use-case modules already present in the scanned project.

## Check These Paths First
- {{project_root}}/backend/services/
- {{project_root}}/services/
- {{project_root}}/src/services/

## Patterns
### Detected service files
- Detected: `skilgen/api/service.py`
### Service boundary pattern
- Keep orchestration, validation, and transport concerns separate from business logic.
- Extend the nearest existing service module before creating another service namespace.

## How-To
1. Start from the closest service file in the detected list.
2. Reuse the current service naming and return-shape conventions.
3. Add endpoint or unit coverage for the service path you change.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `backend/services`
- Read `../../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../SKILL.md
- ../api/SKILL.md
- ../testing/SKILL.md
- ../routes/SKILL.md
- ../../requirements/SKILL.md
