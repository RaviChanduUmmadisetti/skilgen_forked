---
name: backend-testing
version: 0.1.0
domain: backend
sub_domain: testing
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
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

## References
- ../SKILL.md
- ../api/SKILL.md
- ../routes/SKILL.md
- ../services/SKILL.md
