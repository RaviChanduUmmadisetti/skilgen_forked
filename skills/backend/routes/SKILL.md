---
name: backend-routes
version: 0.1.0
domain: backend
sub_domain: routes
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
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
- Detected: `skilgen/api/server.py`
- Detected: `skilgen/api/service.py`
### Route extension pattern
- Extend the closest existing route or controller area before creating a new top-level folder.
- Keep request parsing at the edge and move business logic into services.

## How-To
1. Start with the closest existing route file from the detected list.
2. Trace the handler to the service or use-case layer before making changes.
3. Add endpoint tests for every touched success and failure path.

## References
- ../SKILL.md
- ../api/SKILL.md
- ../testing/SKILL.md
- ../services/SKILL.md
- ../../requirements/SKILL.md
