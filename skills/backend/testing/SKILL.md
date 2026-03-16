---
name: backend-testing
version: 0.1.0
domain: backend
sub_domain: testing
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../SKILL.md
  - ../api/SKILL.md
  - ../routes/SKILL.md
  - ../services/SKILL.md
status: active
---

# Backend Testing Skill

## Overview
Verification rules for backend work, especially endpoint coverage.

## Check These Paths First
- {{project_root}}/tests/
- {{project_root}}/backend/tests/
- {{project_root}}/server/tests/

## Patterns
### Endpoint-first verification
- Build a checklist from changed routes, not only changed files.
- Test happy paths and failure modes for each impacted endpoint.

## How-To
1. Enumerate every endpoint touched by the feature.
2. Add or update tests for success and failure cases.
3. Run the relevant test suite before closing the work.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `backend/testing`
- Read `../../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../SKILL.md
- ../api/SKILL.md
- ../routes/SKILL.md
- ../services/SKILL.md
