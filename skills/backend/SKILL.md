---
name: backend
version: 0.1.0
domain: backend
sub_domain: platform
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
references:
  - ../requirements/SKILL.md
  - ./api/SKILL.md
  - ./testing/SKILL.md
  - ./routes/SKILL.md
  - ./services/SKILL.md
  - ../roadmap/SKILL.md
status: active
---

# Backend Skill

## Overview
Parent skill for server-side work, with an emphasis on scalable service boundaries.

## Check These Paths First
- {{project_root}}/backend/
- {{project_root}}/server/
- {{project_root}}/api/

## Patterns
### Scalable backend structure
- Keep handlers thin and push business logic into services or use-case modules.
- Separate transport, domain logic, and persistence so growth stays manageable.
### Endpoint quality gate
- Every new backend feature must test all affected endpoints.
- Cover success and failure paths for each touched route.

## How-To
1. Confirm the feature in the requirements skill.
2. Identify endpoints, services, data changes, and integrations.
3. Implement the smallest backend slice that satisfies the requirement.
4. Add endpoint coverage before marking the feature complete.

## References
- ../requirements/SKILL.md
- ./api/SKILL.md
- ./testing/SKILL.md
- ./routes/SKILL.md
- ./services/SKILL.md
- ../roadmap/SKILL.md
