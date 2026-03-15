---
name: frontend-components
version: 0.1.0
domain: frontend
sub_domain: components
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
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

## References
- ../SKILL.md
- ../../requirements/SKILL.md
