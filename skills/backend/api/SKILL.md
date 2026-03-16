---
name: backend-api
version: 0.1.0
domain: backend
sub_domain: api
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../SKILL.md
  - ../testing/SKILL.md
  - ../routes/SKILL.md
  - ../services/SKILL.md
  - ../../requirements/SKILL.md
status: active
---

# Backend Api Skill

## Overview
Focused guidance for defining or changing API endpoints.

## Check These Paths First
- {{project_root}}/backend/api/
- {{project_root}}/server/routes/
- {{project_root}}/tests/

## Patterns
### Endpoint lifecycle
- Define the request contract, validate inputs, delegate to services, and map stable responses.
- Keep endpoint behavior easy to test and document.

## How-To
1. List all endpoints created or changed by the feature.
2. Define request and response contracts.
3. Implement the route or controller layer.
4. Add tests for every impacted endpoint.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `backend/api`
- Read `../../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../SKILL.md
- ../testing/SKILL.md
- ../routes/SKILL.md
- ../services/SKILL.md
- ../../requirements/SKILL.md
