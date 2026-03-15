from __future__ import annotations

import os

from skilgen.core.models import ModelSettings, SkilgenConfig


DEFAULT_KEY_ENV = {
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "google": "GOOGLE_API_KEY",
    "groq": "GROQ_API_KEY",
    "openrouter": "OPENROUTER_API_KEY",
}


def resolve_model_settings(config: SkilgenConfig) -> ModelSettings:
    provider = config.model_provider or "openai"
    api_key_env = config.api_key_env or DEFAULT_KEY_ENV.get(provider, "MODEL_API_KEY")
    return ModelSettings(
        provider=provider,
        model=config.model,
        api_key_env=api_key_env,
        api_key_present=bool(os.getenv(api_key_env)),
    )
