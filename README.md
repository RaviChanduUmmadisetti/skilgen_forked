# skilgen

Turn any codebase or requirements document into agent-ready skills.

`skilgen` is the installable product. It analyzes a repo or requirements file and generates reusable agent context such as `AGENTS.md`, `FEATURES.md`, `MANIFEST.md`, and a structured `skills/` tree.

## Install

```bash
pip install skilgen
```

If you are developing locally from source:

```bash
python3 -m pip install --no-build-isolation .
```

## Quick Start

1. Move into the target repository.
2. Initialize Skilgen config.
3. Run a scan or delivery pass from a requirements file.
4. Inspect the generated `skills/`, `FEATURES.md`, and `AGENTS.md`.

```bash
skilgen init --project-root .
skilgen scan --requirements docs/Skilgen_PRD_v2.docx --project-root .
```

## Core Commands

```bash
skilgen --version
skilgen init --project-root .
skilgen fingerprint --project-root .
skilgen intent --requirements docs/Skilgen_PRD_v2.docx
skilgen deliver --requirements docs/Skilgen_PRD_v2.docx --project-root .
```

## Model Configuration

Skilgen keeps model choice provider-agnostic. Configure the model in `skilgen.yml` and supply the matching API key environment variable.

Example:

```yaml
model_provider: openai
model: gpt-5
api_key_env: OPENAI_API_KEY
```

You can switch providers without changing package code:

```yaml
model_provider: anthropic
model: claude-sonnet-4-5
api_key_env: ANTHROPIC_API_KEY
```

The planning side follows the Deep Agents concept described in the local LangChain skills:

- `skills/langchain/SKILL.md`
- `skills/langchain/deep-agents/SKILL.md`

## What Gets Generated

- `AGENTS.md`
- `FEATURES.md`
- `skills/MANIFEST.md`
- `skills/<domain>/SKILL.md`

## Maintainer Note

The forever-running autoresearch-style builder loop is not part of the installable deliverable. It is kept separately under `maintainers/` so the public package stays focused on Skilgen itself.
