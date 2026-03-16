---
name: requirements
version: 0.1.0
domain: requirements
sub_domain: planning
last_updated: 2026-03-16
triggered_by: requirements_pipeline
source_hash: 9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff
references:
  - ../backend/SKILL.md
  - ../frontend/SKILL.md
  - ../roadmap/SKILL.md
status: active
---

# Requirements Skill

## Overview
Start here when the repo is being shaped from a PRD, spec, or feature brief.

## Check These Paths First
- {{project_root}}/docs/
- {{project_root}}/skills/
- {{project_root}}/scripts/
- {{requirements_path}}

## Patterns
### Requirements-first generation
- Extract domains, endpoints, flows, and constraints before creating implementation guidance.
- Keep the skill tree aligned to the product intent, then refine it as real code appears.
### Dynamic pathing
- Use `{{project_root}}` and `{{skill_dir}}` placeholders instead of machine-specific paths.
- Keep references relative to the current `SKILL.md` file.

## How-To
1. Read the latest requirements source.
2. List major implementation domains.
3. Create or update parent and child skills.
4. Refresh the manifest so agents can discover the tree.

## Traceability
- Generated from requirements source hash: `9f6255dc343ec8d1396bd98b1ec55429af9cceb46426660297632540d216afff`
- Domain path: `requirements/planning`
- Read `../../TRACEABILITY.md` for full requirement-to-output mapping.
- Use the detected file patterns in this skill before creating new structure.

## References
- ../backend/SKILL.md
- ../frontend/SKILL.md
- ../roadmap/SKILL.md
