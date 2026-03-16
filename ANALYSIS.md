# Analysis

```json
{
  "framework_fingerprint": {
    "frontend": null,
    "backend": {
      "name": "fastapi",
      "confidence": 0.8500000000000001,
      "evidence": [
        "main.py",
        "pyproject.toml"
      ]
    },
    "test_framework": {
      "name": "unittest",
      "confidence": 0.65,
      "evidence": [
        "test_"
      ]
    },
    "build_tool": {
      "name": "setuptools",
      "confidence": 0.65,
      "evidence": [
        "pyproject.toml"
      ]
    }
  },
  "signals": {
    "backend_routes": [
      "skilgen/api/__init__.py",
      "skilgen/api/jobs.py",
      "skilgen/api/server.py",
      "skilgen/api/service.py"
    ],
    "frontend_routes": [],
    "components": [],
    "services": [
      "skilgen/api/service.py"
    ],
    "tests": [
      "tests/test_api_smoke.py",
      "tests/test_cli.py",
      "tests/test_codebase_signals.py",
      "tests/test_config.py",
      "tests/test_context.py",
      "tests/test_delivery.py",
      "tests/test_feature_extractor.py",
      "tests/test_framework_fingerprint.py",
      "tests/test_jobs.py",
      "tests/test_maintainer_loop.py",
      "tests/test_model_registry.py",
      "tests/test_packaging.py",
      "tests/test_plan_cli.py",
      "tests/test_relationship_mapper.py",
      "tests/test_requirements.py",
      "tests/test_requirements_parser.py",
      "tests/test_roadmap_planner.py",
      "tests/test_roadmap_skills.py",
      "tests/test_sdk.py",
      "tests/test_validate_cli.py"
    ],
    "data_models": [],
    "persistence_layers": [],
    "background_jobs": [
      "skilgen/api/jobs.py",
      "tests/test_jobs.py"
    ],
    "auth_files": [],
    "state_files": [],
    "design_system_files": []
  },
  "detected_domains": [
    {
      "name": "requirements",
      "confidence": 0.99,
      "key_files": [
        "Skilgen_PRD_v2.docx"
      ],
      "key_patterns": [
        "requirements-first generation",
        "skill scaffolding"
      ],
      "sub_domains": [
        "planning"
      ]
    },
    {
      "name": "backend",
      "confidence": 0.8,
      "key_files": [
        "scripts/autoresearch_delivery_loop.py",
        "skills/backend/SKILL.md"
      ],
      "key_patterns": [
        "endpoint quality gate",
        "service boundaries"
      ],
      "sub_domains": [
        "api",
        "testing"
      ]
    },
    {
      "name": "frontend",
      "confidence": 0.8,
      "key_files": [
        "skills/frontend/SKILL.md"
      ],
      "key_patterns": [
        "route-driven structure",
        "shared components"
      ],
      "sub_domains": [
        "components"
      ]
    },
    {
      "name": "roadmap",
      "confidence": 0.8,
      "key_files": [
        "skills/roadmap/SKILL.md"
      ],
      "key_patterns": [
        "phase-based delivery",
        "plan persistence"
      ],
      "sub_domains": [
        "phase-0",
        "phase-1",
        "phase-2",
        "phase-3"
      ]
    }
  ],
  "skill_tree": [
    {
      "path": "skills/requirements/SKILL.md",
      "domain": "requirements",
      "parent_skill": null,
      "child_skills": [],
      "cross_references": [
        "skills/backend/SKILL.md",
        "skills/frontend/SKILL.md",
        "skills/roadmap/SKILL.md"
      ]
    },
    {
      "path": "skills/backend/SKILL.md",
      "domain": "backend",
      "parent_skill": null,
      "child_skills": [
        "skills/backend/api/SKILL.md",
        "skills/backend/testing/SKILL.md",
        "skills/backend/routes/SKILL.md",
        "skills/backend/services/SKILL.md"
      ],
      "cross_references": [
        "skills/requirements/SKILL.md",
        "skills/roadmap/SKILL.md"
      ]
    },
    {
      "path": "skills/frontend/SKILL.md",
      "domain": "frontend",
      "parent_skill": null,
      "child_skills": [
        "skills/frontend/components/SKILL.md"
      ],
      "cross_references": [
        "skills/requirements/SKILL.md",
        "skills/roadmap/SKILL.md"
      ]
    },
    {
      "path": "skills/roadmap/SKILL.md",
      "domain": "roadmap",
      "parent_skill": null,
      "child_skills": [],
      "cross_references": [
        "skills/requirements/SKILL.md"
      ]
    }
  ],
  "import_graph": {
    "setup.py": [
      "setuptools"
    ],
    "skilgen/delivery.py": [
      "__future__",
      "pathlib",
      "skilgen.agents",
      "skilgen.core.config",
      "skilgen.core.context",
      "skilgen.core.requirements",
      "skilgen.generators.package",
      "skilgen.generators.skills",
      "time"
    ],
    "skilgen/deep_agents_core.py": [
      "__future__",
      "asyncio",
      "deepagents",
      "json",
      "langchain.chat_models",
      "os",
      "skilgen.agents.model_registry",
      "skilgen.core.config",
      "typing"
    ],
    "skilgen/sdk.py": [
      "__future__",
      "pathlib",
      "skilgen.api.service",
      "skilgen.core.config",
      "skilgen.delivery"
    ],
    "skilgen/__init__.py": [
      "skilgen.agents",
      "skilgen.delivery",
      "skilgen.sdk"
    ],
    "skilgen/deep_agents_runtime.py": [
      "__future__",
      "dataclasses",
      "deepagents",
      "json",
      "langchain.chat_models",
      "langchain_core.tools",
      "os",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.feature_extractor",
      "skilgen.agents.framework_fingerprint",
      "skilgen.agents.model_registry",
      "skilgen.agents.relationship_mapper",
      "skilgen.agents.requirements_parser",
      "skilgen.agents.roadmap_planner",
      "skilgen.core.config",
      "skilgen.core.context",
      "skilgen.core.requirements",
      "skilgen.core.validation",
      "skilgen.deep_agents_core",
      "skilgen.generators.package",
      "skilgen.generators.skills",
      "typing"
    ],
    "tests/test_requirements_parser.py": [
      "pathlib",
      "skilgen.agents.requirements_parser",
      "tempfile",
      "unittest"
    ],
    "tests/test_packaging.py": [
      "pathlib",
      "subprocess",
      "sys",
      "tempfile",
      "unittest"
    ],
    "tests/test_feature_extractor.py": [
      "pathlib",
      "skilgen.agents.feature_extractor",
      "tempfile",
      "unittest"
    ],
    "tests/test_roadmap_skills.py": [
      "pathlib",
      "skilgen.core.requirements",
      "skilgen.generators.skills",
      "tempfile",
      "unittest"
    ],
    "tests/test_api_smoke.py": [
      "__future__",
      "json",
      "pathlib",
      "skilgen.api.server",
      "tempfile",
      "threading",
      "time",
      "unittest",
      "urllib.parse",
      "urllib.request"
    ],
    "tests/test_model_registry.py": [
      "os",
      "skilgen.agents.model_registry",
      "skilgen.core.models",
      "unittest"
    ],
    "tests/test_plan_cli.py": [
      "json",
      "subprocess",
      "sys",
      "unittest"
    ],
    "tests/test_delivery.py": [
      "pathlib",
      "skilgen.delivery",
      "tempfile",
      "unittest"
    ],
    "tests/test_framework_fingerprint.py": [
      "pathlib",
      "skilgen.agents.framework_fingerprint",
      "tempfile",
      "unittest"
    ],
    "tests/test_sdk.py": [
      "pathlib",
      "skilgen.sdk",
      "tempfile",
      "time",
      "unittest"
    ],
    "tests/test_requirements.py": [
      "pathlib",
      "skilgen.core.requirements",
      "tempfile",
      "unittest"
    ],
    "tests/test_validate_cli.py": [
      "json",
      "subprocess",
      "sys",
      "unittest"
    ],
    "tests/test_roadmap_planner.py": [
      "skilgen.agents.roadmap_planner",
      "skilgen.core.models",
      "unittest"
    ],
    "tests/test_relationship_mapper.py": [
      "pathlib",
      "skilgen.agents.relationship_mapper",
      "tempfile",
      "unittest"
    ],
    "tests/test_config.py": [
      "pathlib",
      "skilgen.core.config",
      "tempfile",
      "unittest"
    ],
    "tests/test_jobs.py": [
      "pathlib",
      "skilgen.api.jobs",
      "skilgen.api.service",
      "tempfile",
      "time",
      "unittest"
    ],
    "tests/test_context.py": [
      "pathlib",
      "skilgen.core.context",
      "skilgen.core.requirements",
      "tempfile",
      "unittest"
    ],
    "tests/test_maintainer_loop.py": [
      "json",
      "pathlib",
      "subprocess",
      "sys",
      "tempfile",
      "unittest"
    ],
    "tests/test_cli.py": [
      "json",
      "pathlib",
      "subprocess",
      "sys",
      "tempfile",
      "unittest"
    ],
    "tests/test_codebase_signals.py": [
      "pathlib",
      "skilgen.agents.codebase_signals",
      "tempfile",
      "unittest"
    ],
    "maintainers/autoresearch_delivery_loop.py": [
      "__future__",
      "argparse",
      "json",
      "pathlib",
      "shutil",
      "skilgen.delivery",
      "subprocess",
      "sys"
    ],
    "scripts/bump_version.py": [
      "__future__",
      "argparse",
      "pathlib",
      "re"
    ],
    "scripts/run_requirements_pipeline.py": [
      "__future__",
      "argparse",
      "json",
      "pathlib",
      "skilgen.delivery",
      "sys"
    ],
    "skilgen/core/config.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models"
    ],
    "skilgen/core/models.py": [
      "__future__",
      "dataclasses",
      "pathlib"
    ],
    "skilgen/core/__init__.py": [],
    "skilgen/core/context.py": [
      "__future__",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.framework_fingerprint",
      "skilgen.core.models"
    ],
    "skilgen/core/requirements.py": [
      "__future__",
      "hashlib",
      "html",
      "pathlib",
      "re",
      "skilgen.core.models",
      "zipfile"
    ],
    "skilgen/core/validation.py": [
      "__future__",
      "pathlib",
      "skilgen.agents.codebase_signals"
    ],
    "skilgen/agents/roadmap_planner.py": [
      "__future__",
      "skilgen.agents.model_registry",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "skilgen/agents/codebase_signals.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models"
    ],
    "skilgen/agents/requirements_parser.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models",
      "skilgen.core.requirements",
      "skilgen.deep_agents_core"
    ],
    "skilgen/agents/__init__.py": [
      "skilgen.agents.codebase_signals",
      "skilgen.agents.feature_extractor",
      "skilgen.agents.framework_fingerprint",
      "skilgen.agents.model_registry",
      "skilgen.agents.relationship_mapper",
      "skilgen.agents.requirements_parser",
      "skilgen.agents.roadmap_planner"
    ],
    "skilgen/agents/framework_fingerprint.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models"
    ],
    "skilgen/agents/feature_extractor.py": [
      "__future__",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.requirements_parser",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "skilgen/agents/model_registry.py": [
      "__future__",
      "os",
      "skilgen.core.models"
    ],
    "skilgen/agents/relationship_mapper.py": [
      "__future__",
      "ast",
      "pathlib"
    ],
    "skilgen/cli/__init__.py": [],
    "skilgen/cli/main.py": [
      "__future__",
      "argparse",
      "json",
      "os",
      "pathlib",
      "skilgen",
      "skilgen.agents",
      "skilgen.agents.requirements_parser",
      "skilgen.api.server",
      "skilgen.api.service",
      "skilgen.core.config",
      "skilgen.delivery",
      "sys"
    ],
    "skilgen/api/service.py": [
      "__future__",
      "pathlib",
      "skilgen.api.jobs",
      "skilgen.deep_agents_runtime",
      "skilgen.delivery",
      "typing"
    ],
    "skilgen/api/server.py": [
      "__future__",
      "http.server",
      "json",
      "skilgen.api.service",
      "urllib.parse"
    ],
    "skilgen/api/__init__.py": [
      "skilgen.api.server"
    ],
    "skilgen/api/jobs.py": [
      "__future__",
      "concurrent.futures",
      "dataclasses",
      "datetime",
      "itertools",
      "json",
      "pathlib",
      "threading",
      "typing"
    ],
    "skilgen/generators/package.py": [
      "__future__",
      "json",
      "pathlib",
      "skilgen.agents",
      "skilgen.agents.feature_extractor",
      "skilgen.core.config",
      "skilgen.core.context",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "skilgen/generators/skills.py": [
      "__future__",
      "datetime",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.requirements_parser",
      "skilgen.agents.roadmap_planner",
      "skilgen.core.config",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "skilgen/generators/__init__.py": [],
    "build/lib/skilgen/delivery.py": [
      "__future__",
      "pathlib",
      "skilgen.agents",
      "skilgen.core.config",
      "skilgen.core.context",
      "skilgen.core.requirements",
      "skilgen.generators.package",
      "skilgen.generators.skills",
      "time"
    ],
    "build/lib/skilgen/deep_agents_core.py": [
      "__future__",
      "asyncio",
      "deepagents",
      "json",
      "langchain.chat_models",
      "os",
      "skilgen.agents.model_registry",
      "skilgen.core.config",
      "typing"
    ],
    "build/lib/skilgen/sdk.py": [
      "__future__",
      "pathlib",
      "skilgen.api.service",
      "skilgen.core.config",
      "skilgen.delivery"
    ],
    "build/lib/skilgen/__init__.py": [
      "skilgen.agents",
      "skilgen.delivery",
      "skilgen.sdk"
    ],
    "build/lib/skilgen/deep_agents_runtime.py": [
      "__future__",
      "dataclasses",
      "deepagents",
      "json",
      "langchain.chat_models",
      "langchain_core.tools",
      "os",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.feature_extractor",
      "skilgen.agents.framework_fingerprint",
      "skilgen.agents.model_registry",
      "skilgen.agents.relationship_mapper",
      "skilgen.agents.requirements_parser",
      "skilgen.agents.roadmap_planner",
      "skilgen.core.config",
      "skilgen.core.context",
      "skilgen.core.requirements",
      "skilgen.core.validation",
      "skilgen.deep_agents_core",
      "skilgen.generators.package",
      "skilgen.generators.skills",
      "typing"
    ],
    "build/lib/skilgen/core/config.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models"
    ],
    "build/lib/skilgen/core/models.py": [
      "__future__",
      "dataclasses",
      "pathlib"
    ],
    "build/lib/skilgen/core/__init__.py": [],
    "build/lib/skilgen/core/context.py": [
      "__future__",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.framework_fingerprint",
      "skilgen.core.models"
    ],
    "build/lib/skilgen/core/requirements.py": [
      "__future__",
      "hashlib",
      "html",
      "pathlib",
      "re",
      "skilgen.core.models",
      "zipfile"
    ],
    "build/lib/skilgen/core/validation.py": [
      "__future__",
      "pathlib",
      "skilgen.agents.codebase_signals"
    ],
    "build/lib/skilgen/agents/roadmap_planner.py": [
      "__future__",
      "skilgen.agents.model_registry",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "build/lib/skilgen/agents/codebase_signals.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models"
    ],
    "build/lib/skilgen/agents/requirements_parser.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models",
      "skilgen.core.requirements",
      "skilgen.deep_agents_core"
    ],
    "build/lib/skilgen/agents/__init__.py": [
      "skilgen.agents.codebase_signals",
      "skilgen.agents.feature_extractor",
      "skilgen.agents.framework_fingerprint",
      "skilgen.agents.model_registry",
      "skilgen.agents.relationship_mapper",
      "skilgen.agents.requirements_parser",
      "skilgen.agents.roadmap_planner"
    ],
    "build/lib/skilgen/agents/framework_fingerprint.py": [
      "__future__",
      "pathlib",
      "skilgen.core.models"
    ],
    "build/lib/skilgen/agents/feature_extractor.py": [
      "__future__",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.requirements_parser",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "build/lib/skilgen/agents/model_registry.py": [
      "__future__",
      "os",
      "skilgen.core.models"
    ],
    "build/lib/skilgen/agents/relationship_mapper.py": [
      "__future__",
      "ast",
      "pathlib"
    ],
    "build/lib/skilgen/cli/__init__.py": [],
    "build/lib/skilgen/cli/main.py": [
      "__future__",
      "argparse",
      "json",
      "os",
      "pathlib",
      "skilgen",
      "skilgen.agents",
      "skilgen.agents.requirements_parser",
      "skilgen.api.server",
      "skilgen.api.service",
      "skilgen.core.config",
      "skilgen.delivery",
      "sys"
    ],
    "build/lib/skilgen/api/service.py": [
      "__future__",
      "pathlib",
      "skilgen.api.jobs",
      "skilgen.deep_agents_runtime",
      "skilgen.delivery",
      "typing"
    ],
    "build/lib/skilgen/api/server.py": [
      "__future__",
      "http.server",
      "json",
      "skilgen.api.service",
      "urllib.parse"
    ],
    "build/lib/skilgen/api/__init__.py": [
      "skilgen.api.server"
    ],
    "build/lib/skilgen/api/jobs.py": [
      "__future__",
      "concurrent.futures",
      "dataclasses",
      "datetime",
      "itertools",
      "json",
      "pathlib",
      "threading",
      "typing"
    ],
    "build/lib/skilgen/generators/package.py": [
      "__future__",
      "json",
      "pathlib",
      "skilgen.agents",
      "skilgen.agents.feature_extractor",
      "skilgen.core.config",
      "skilgen.core.context",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "build/lib/skilgen/generators/skills.py": [
      "__future__",
      "datetime",
      "pathlib",
      "skilgen.agents.codebase_signals",
      "skilgen.agents.requirements_parser",
      "skilgen.agents.roadmap_planner",
      "skilgen.core.config",
      "skilgen.core.models",
      "skilgen.deep_agents_core"
    ],
    "build/lib/skilgen/generators/__init__.py": []
  }
}
```
