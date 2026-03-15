# Skilgen PRD Phase 3 Addendum

Date: 2026-03-15

This addendum captures the remaining Phase 3 requirements identified during implementation of Phases 0-2.

## Goal

Phase 3 should focus on product ergonomics, developer trust, and continuous update workflows around the already-working analysis and skill generation engine.

## Additional Phase 3 Requirements

### Watch And Update Flows

- Add `skilgen watch` so codebase changes can trigger re-analysis and regeneration automatically.
- Add explicit update workflows that let users refresh all skills or a targeted subset.
- Support dry-run and preview behavior before writing files.

### Guided User Workflow

- Improve the public product flow from command-by-command usage to a clearer lifecycle:
  - analyze
  - preview
  - generate
  - validate
  - inspect outputs
- Make output expectations obvious before file writes happen.

### SDK And Embedding Ergonomics

- Expose a cleaner programmatic API for embedding Skilgen in external tooling.
- Provide stable Python entrypoints for analysis, generation, validation, reporting, and updates.
- Document embedding flows separately from CLI usage.

### Long-Running And Job-Style Execution

- Add better support for long-running generation and update jobs.
- Support progress tracking, resumable execution, and clearer lifecycle reporting for background work.

### Output Explainability

- Improve generated outputs so users can understand why each skill exists.
- Add stronger traceability from requirement or code evidence to generated skill files.
- Make the relationship between source evidence and generated outputs inspectable.

### Deeper Codebase Pattern Coverage

- Expand detection beyond current route, service, component, test, and import patterns.
- Add support for:
  - data models
  - persistence layers
  - background jobs
  - auth and security flows
  - state management conventions
  - design system patterns

### Frontend Depth

- Add richer frontend child-skill generation for:
  - state management
  - data fetching
  - layouts
  - forms
  - navigation systems

### Traceability And Selective Generation

- Map requirements to generated outputs more explicitly.
- Support selective regeneration such as:
  - backend only
  - roadmap only
  - summaries only
  - preview without write

### Validation And Quality

- Extend validation beyond structure to include quality and completeness checks.
- Flag weak or low-confidence generated guidance more clearly.

### Documentation And Onboarding

- Add more onboarding examples for:
  - existing repos
  - requirements-only repos
  - mixed frontend/backend repos
- Add troubleshooting and interpretation guidance for generated outputs.

## Expected Outcome

When Phase 3 is complete, Skilgen should feel polished for both CLI users and teams embedding it programmatically, while preserving the current code-aware skills generation already delivered in Phases 0-2.
