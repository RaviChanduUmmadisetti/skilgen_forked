# Scripts

## `run_requirements_pipeline.py`
This script is the compatibility entrypoint for the requirements runner:

1. Ingest the requirements source.
2. Extract domain signals from the document.
3. Generate project docs and the skill tree.
4. Materialize starter code scaffolding under `skilgen/`.

### Usage
```bash
python3 scripts/run_requirements_pipeline.py \
  --requirements docs/Skilgen_PRD_v2.docx \
  --project-root .
```

### Notes
- The script supports `.docx`, `.md`, and `.txt` inputs.
- Generated `references` always stay relative to the current skill file.
- The output is designed to be rerun as the requirements evolve.

## `autoresearch_delivery_loop.py`
This is the higher-level loop for the workflow you described:

1. Generate code and docs from the requirements source.
2. Run tests.
3. Optionally create a branch, push it, and open a PR.

### Usage
```bash
python3 scripts/autoresearch_delivery_loop.py \
  --requirements docs/Skilgen_PRD_v2.docx \
  --project-root . \
  --branch codex/requirements-delivery
```

Optional git delivery:
```bash
python3 scripts/autoresearch_delivery_loop.py \
  --requirements docs/Skilgen_PRD_v2.docx \
  --project-root . \
  --push \
  --open-pr
```

### Related commands
```bash
python3 -m skilgen.cli.main --version
python3 -m skilgen.cli.main init --project-root .
python3 -m skilgen.cli.main fingerprint --project-root .
python3 -m skilgen.cli.main intent --requirements docs/Skilgen_PRD_v2.docx
```
