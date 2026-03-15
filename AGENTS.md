# Skilgen Agent Contract

## Project Overview
Skilgen turns a codebase or requirements document into a living skills system that AI coding agents can use immediately. The repository is organized around generated and curated skill files, plus scripts that can regenerate those files as requirements or implementation details change.

## Architecture Summary
The current repository is intentionally lightweight and centered on generation:

- `docs/` stores source requirements documents such as PRDs.
- `skills/` stores the agent-readable skill tree.
- `scripts/` contains the requirements-to-skills pipeline.

The expected long-term shape follows the PRD: a requirements ingestion stage, domain planning stage, and materialization stage that writes `AGENTS.md`, `FEATURES.md`, `MANIFEST.md`, and nested `SKILL.md` files.

## Domain Map
- `requirements`: Source-of-truth product intent, feature inventory, domain extraction, and scaffolding rules.
- `backend`: API, service, data, and test conventions for server-side delivery.
- `frontend`: UI, routing, state, and test conventions for client-side delivery.
- `langchain`: Deep Agents, LangGraph orchestration, memory, persistence, and framework-selection guidance for the AI pipeline.

## Patterns And Conventions
- Keep skill references relative to the current `SKILL.md` file so the tree can move across repos without breaking.
- Prefer dynamic path placeholders such as `{{project_root}}`, `{{skill_dir}}`, and `{{requirements_path}}` inside generated guidance.
- Treat `docs/` and the requirements skill as planning inputs, not implementation truth once code exists.
- When a new feature is developed, test all affected endpoints before considering the work complete.
- If the feature adds or changes backend behavior, validate both happy path and failure path responses for every touched endpoint.
- Keep generated scripts idempotent so rerunning them updates files safely instead of depending on manual cleanup.

## Key Files Reference
- `docs/Skilgen_PRD_v2.docx`: Primary product requirements input.
- `skills/MANIFEST.md`: Entry point for the skill tree.
- `skills/requirements/SKILL.md`: Requirements analysis and planning guidance.
- `skills/backend/SKILL.md`: Parent backend skill.
- `skills/frontend/SKILL.md`: Parent frontend skill.
- `skills/langchain/SKILL.md`: Parent LangChain and Deep Agents skill.
- `skills/langchain/deep-agents/SKILL.md`: Deep Agents implementation guidance with upstream references.
- `scripts/run_requirements_pipeline.py`: Requirements-driven skill generator.
- `scripts/autoresearch_delivery_loop.py`: Requirements-driven generate/test/git workflow runner.

## How To Add A Feature
1. Update the relevant requirements source in `docs/` if product scope changed.
2. Run `python3 scripts/autoresearch_delivery_loop.py --requirements docs/Skilgen_PRD_v2.docx --project-root .`.
3. Implement the feature in the correct domain area once application code exists.
4. Update or add domain-specific `SKILL.md` guidance if the implementation introduces a new reusable pattern.
5. Test all affected endpoints and core flows before closing the feature.

## How To Add A Component
1. Check `skills/frontend/SKILL.md` and `skills/frontend/components/SKILL.md`.
2. Reuse existing naming and folder conventions for the target domain.
3. Link any new sub-domain skill from both the parent skill and `skills/MANIFEST.md`.

## Things To Never Do
- Do not hard-code absolute local paths inside skill references.
- Do not add a new feature without checking whether the requirements skill or manifest already covers it.
- Do not ship backend feature work without testing all changed endpoints.
- Do not break bidirectional references between related `SKILL.md` files.

## Skill Tree Reference
- `skills/requirements/SKILL.md`
- `skills/backend/SKILL.md`
- `skills/backend/api/SKILL.md`
- `skills/backend/testing/SKILL.md`
- `skills/frontend/SKILL.md`
- `skills/frontend/components/SKILL.md`
- `skills/langchain/SKILL.md`
- `skills/langchain/deep-agents/SKILL.md`
