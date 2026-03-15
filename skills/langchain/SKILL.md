---
name: langchain
version: 0.1.0
domain: langchain
sub_domain: platform
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
references:
  - ../requirements/SKILL.md
  - ./deep-agents/SKILL.md
  - ../roadmap/SKILL.md
status: active
---

# Langchain Skill

## Overview
Parent skill for LangChain, LangGraph, and Deep Agents decisions in this project.

## Check These Paths First
- {{project_root}}/skilgen/agents/
- {{project_root}}/skilgen/core/
- {{project_root}}/maintainers/
- {{project_root}}/skills/langchain/

## Patterns
### Deep Agents as the primary orchestration model
- Prefer a planner-plus-subagent structure for repo analysis and generation tasks.
- Keep orchestration separate from parsing, generation, and delivery utilities.
### Local skill plus upstream reference model
- Keep repo policy in local skills and link upstream LangChain skills for reusable implementation guidance.

## How-To
1. Start here for agent design, orchestration, memory, persistence, or middleware work.
2. Open the Deep Agents child skill for implementation details.
3. Use upstream LangChain skill references when deciding framework shape or package dependencies.

## References
- ../requirements/SKILL.md
- ./deep-agents/SKILL.md
- ../roadmap/SKILL.md
