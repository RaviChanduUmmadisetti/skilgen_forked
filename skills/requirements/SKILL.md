---
name: requirements
version: 0.1.0
domain: requirements
sub_domain: planning
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
references:
  - ../backend/SKILL.md
  - ../frontend/SKILL.md
  - ../langchain/SKILL.md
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

## References
- ../backend/SKILL.md
- ../frontend/SKILL.md
- ../langchain/SKILL.md
- ../roadmap/SKILL.md
