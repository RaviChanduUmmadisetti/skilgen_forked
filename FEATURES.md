# Features

Search this file before implementing any feature to avoid duplicating work.

| Feature Name | Domain | Location | Description | Status | Last Modified |
| --- | --- | --- | --- | --- | --- |
| Requirements-driven scan | requirements | `docs/Skilgen_PRD_v2.docx` | Parses the PRD and builds the skill tree and starter scaffold. | active | current |
| Framework fingerprint agent | analysis | `skilgen/agents/framework_fingerprint.py` | Detects likely frontend, backend, test, and build frameworks from repo evidence. | active | current |
| Requirements parser agent | analysis | `skilgen/agents/requirements_parser.py` | Extracts project intent from a requirements document before code exists. | active | current |
| HTTP API surface | api | `skilgen/api/server.py` | Exposes health, fingerprint, intent, plan, deliver, status, and report endpoints. | active | current |
| Maintainer delivery loop | backend | `maintainers/autoresearch_delivery_loop.py` | Separate maintainer workflow for long-running build and delivery automation. | active | current |
| Frontend skill scaffold | frontend | `skills/frontend/SKILL.md` | Captures scalable UI conventions derived from requirements. | active | current |
