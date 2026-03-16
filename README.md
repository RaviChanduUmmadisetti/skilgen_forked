# skilgen

Turn any codebase or requirements document into agent-ready skills.

`skilgen` is the installable product. You give it a codebase folder or a requirements document, and it writes back reusable outputs such as `AGENTS.md`, `FEATURES.md`, `MANIFEST.md`, and a structured `skills/` tree.

Requires Python `3.11+`.

## Install

```bash
pip install skilgen
```

If you are developing locally from source:

```bash
python3 -m pip install .
```

Quick install verification:

```bash
skilgen --version
skilgen init --project-root .
```

For maintainers preparing a release, see `RELEASING.md`.

## Quick Start

1. Move into the target repository.
2. Initialize Skilgen config in that folder.
3. Run a scan or delivery pass using the project folder and a requirements file.
4. Inspect the generated output files in the same folder.

```bash
skilgen init --project-root .
skilgen scan --requirements docs/product-requirements.docx --project-root .
skilgen update --requirements docs/product-requirements.docx --project-root . --target skills --domain backend
skilgen watch --requirements docs/product-requirements.docx --project-root . --once
```

Replace `docs/product-requirements.docx` with your own requirements file path.

Input:
- a project folder passed with `--project-root`
- optionally a requirements file passed with `--requirements`

Output:
- `ANALYSIS.md`
- `AGENTS.md`
- `FEATURES.md`
- `REPORT.md`
- `TRACEABILITY.md`
- `skills/MANIFEST.md`
- `skills/GRAPH.md`
- `skills/<domain>/SKILL.md`
- route, service, and component-specific skill files when matching code patterns are detected
- data, persistence, auth, job, state, and design-system signal coverage in analysis and reporting
- domain summary files such as `skills/backend/SUMMARY.md` and `skills/frontend/components/SUMMARY.md`
- selective generation for docs-only, skills-only, or specific domains
- watch/update flows for repeated regeneration
- config and analysis metadata in the same project folder

## Core Commands

```bash
skilgen --version
skilgen init --project-root .
skilgen fingerprint --project-root .
skilgen map --project-root .
skilgen analyze --project-root . --requirements docs/product-requirements.docx
skilgen intent --requirements docs/product-requirements.docx
skilgen features --requirements docs/product-requirements.docx --project-root .
skilgen plan --requirements docs/product-requirements.docx --project-root .
skilgen preview --requirements docs/product-requirements.docx --project-root .
skilgen deliver --requirements docs/product-requirements.docx --project-root .
skilgen update --requirements docs/product-requirements.docx --project-root .
skilgen watch --requirements docs/product-requirements.docx --project-root .
skilgen status --project-root .
skilgen report --project-root .
skilgen validate --project-root .
skilgen serve --host 127.0.0.1 --port 8000
```

Selective generation options for `scan`, `deliver`, and `update`:

```bash
--target all|docs|skills
--domain requirements --domain backend --domain frontend --domain roadmap
--dry-run
```

`watch` also supports:

```bash
--interval 2.0
--cycles 5
--once
```

## Python SDK

Skilgen also exposes a programmatic Python API for embedding in other tools:

```python
from skilgen.sdk import analyze_project, deliver_project, init_project

init_project(".")
analysis = analyze_project(".", "docs/product-requirements.docx")
generated = deliver_project(
    "docs/product-requirements.docx",
    ".",
    targets=("skills",),
    domains=("backend",),
)
```

Useful SDK entrypoints:
- `init_project`
- `analyze_project`
- `deliver_project`
- `update_project`
- `watch_project`
- `start_deliver_job`
- `get_job_status`
- `list_project_jobs`
- `project_status`
- `project_report`
- `validate_project_outputs`

## API Endpoints

When running `skilgen serve`, the following endpoints are available:

- `GET /health`
- `POST /fingerprint`
- `POST /map`
- `POST /analyze`
- `POST /intent`
- `POST /features`
- `POST /plan`
- `POST /preview`
- `POST /deliver`
- `POST /jobs/deliver`
- `POST /jobs/{job_id}/cancel`
- `POST /jobs/{job_id}/resume`
- `GET /jobs`
- `GET /jobs/{job_id}`
- `GET /status`
- `GET /report`
- `GET /validate`

Every API response includes `api_version`. `/status` returns generated artifact presence and counts. `/report` returns a compact summary plus detected signal counts for routes, components, services, tests, models, persistence, jobs, auth, state, and design-system files. `/preview` returns the files Skilgen would write without mutating the project. `validate` now returns structural errors, quality warnings, coverage counts, and a `completeness_score`. Generated skill trees also include `skills/GRAPH.md` so the cross references are inspectable, and `TRACEABILITY.md` explains how requirements and code evidence map to the generated outputs. The job endpoints let callers start a background deliver run, persist job state under `.skilgen/jobs/`, cancel queued or running work, and resume cancelled or failed deliver jobs.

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

## Maintainer Note

The forever-running builder loop is not part of the installable deliverable. It is kept separately under `maintainers/` so the public package stays focused on Skilgen itself.

You can smoke test that maintainer loop locally with:

```bash
python3 maintainers/autoresearch_delivery_loop.py \
  --requirements docs/product-requirements.docx \
  --project-root . \
  --test-command "python3 -m unittest discover -s tests"
```

## OSS Readiness

- MIT licensed
- installable through `pip install skilgen`
- local source install supported through `python3 -m pip install .`
- CLI entrypoint exposed as `skilgen`
- CI workflow for tests and packaging checks
- tag-driven release workflow for PyPI publishing
- version bump helper at `scripts/bump_version.py`
