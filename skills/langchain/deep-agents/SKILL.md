---
name: langchain-deep-agents
version: 0.1.0
domain: langchain
sub_domain: deep-agents
last_updated: 2026-03-15
triggered_by: requirements_pipeline
source_hash: 3dc90ea6167094bb5d6aa4b77baffedeca37e16266c7e562a46b8d45375271aa
references:
  - ../SKILL.md
  - ../../backend/SKILL.md
  - ../../requirements/SKILL.md
status: active
---

# Langchain Deep Agents Skill

## Overview
Use this skill when building the analysis engine, generator orchestration, or autonomous delivery loop.

## Check These Paths First
- {{project_root}}/skilgen/
- {{project_root}}/skilgen/agents/
- {{project_root}}/scripts/autoresearch_delivery_loop.py
- {{project_root}}/docs/

## Patterns
### Orchestrator plus targeted workers
- Keep a top-level orchestrator for planning, progress, and final result assembly.
- Delegate requirements parsing, skill generation, testing, and framework detection to focused workers.
### Persistence and human-in-the-loop checkpoints
- Persist intermediate artifacts so runs are inspectable.
- Add explicit approvals before pushing branches or opening PRs.

## How-To
1. Produce a structured context object from the requirements source.
2. Plan domains, skills, docs, and code artifacts before writing files.
3. Run tests before any git delivery step.
4. Only branch, push, or open a PR after validation passes.

## References
- ../SKILL.md
- ../../backend/SKILL.md
- ../../requirements/SKILL.md
