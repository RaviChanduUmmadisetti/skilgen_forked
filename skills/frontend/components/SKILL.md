---
name: frontend-components
version: 0.1.0
domain: frontend
sub_domain: components
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../SKILL.md
  - ../../requirements/SKILL.md
status: active
---

# Frontend Components Skill

## Overview
Guidance for reusable components and UI composition.

## Check These Paths First
- {{project_root}}/frontend/components/
- {{project_root}}/src/components/
- {{project_root}}/app/components/

## Patterns
### Dynamic location awareness
- Resolve the nearest existing component folder before creating a new one.
- Avoid hard-coded paths copied from another repo.
### Detected component files
- No reusable component files were detected.

## How-To
1. Find the nearest existing feature or shared component folder.
2. Match naming and export conventions for that area.
3. Add tests or story coverage if the project uses them.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `frontend/components`
- Read `../../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../SKILL.md
- ../../requirements/SKILL.md
