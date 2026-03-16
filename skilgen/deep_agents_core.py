from __future__ import annotations

import json
import os
from typing import Callable

from skilgen.agents.model_registry import resolve_model_settings
from skilgen.core.config import DEFAULT_CONFIG

try:
    from deepagents import create_deep_agent
    from langchain.chat_models import init_chat_model
except ImportError:  # pragma: no cover
    create_deep_agent = None
    init_chat_model = None


def _model_name() -> str:
    settings = resolve_model_settings(DEFAULT_CONFIG)
    provider = settings.provider or "openai"
    model = settings.model or "gpt-4o-mini"
    return f"{provider}:{model}"


def deep_agents_available() -> bool:
    settings = resolve_model_settings(DEFAULT_CONFIG)
    key_env = settings.api_key_env or "OPENAI_API_KEY"
    return bool(create_deep_agent and init_chat_model and os.getenv(key_env))


def _extract_json(text: str) -> dict[str, object]:
    stripped = text.strip()
    if stripped.startswith("{") and stripped.endswith("}"):
        return json.loads(stripped)
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start >= 0 and end > start:
        return json.loads(stripped[start : end + 1])
    raise ValueError("No JSON object found in Deep Agents response")


def run_deep_json(task: str, prompt: str, fallback: Callable[[], dict[str, object]]) -> dict[str, object]:
    required = os.getenv("SKILGEN_DEEPAGENTS_REQUIRED") == "1"
    if not deep_agents_available():
        if required:
            raise RuntimeError("Deep Agents runtime is required but unavailable")
        return fallback()

    agent = create_deep_agent(
        model=init_chat_model(_model_name()),
        system_prompt=(
            "You are Skilgen's internal reasoning engine. "
            "Return only valid JSON matching the requested shape."
        ),
    )
    try:
        result = agent.invoke({"messages": [{"role": "user", "content": f"Task: {task}\n\n{prompt}"}]})
        messages = result.get("messages", []) if isinstance(result, dict) else []
        if not messages:
            if required:
                raise RuntimeError("Deep Agents returned no messages")
            return fallback()
        content = getattr(messages[-1], "content", messages[-1].get("content", ""))
        if isinstance(content, list):
            text = "".join(part.get("text", "") if isinstance(part, dict) else str(part) for part in content)
        else:
            text = str(content)
        return _extract_json(text)
    except Exception:
        if required:
            raise
        return fallback()


def run_deep_text(task: str, prompt: str, fallback: Callable[[], str]) -> str:
    required = os.getenv("SKILGEN_DEEPAGENTS_REQUIRED") == "1"
    if not deep_agents_available():
        if required:
            raise RuntimeError("Deep Agents runtime is required but unavailable")
        return fallback()

    agent = create_deep_agent(
        model=init_chat_model(_model_name()),
        system_prompt=(
            "You are Skilgen's internal content synthesis engine. "
            "Return only the requested markdown text with no surrounding explanation."
        ),
    )
    try:
        result = agent.invoke({"messages": [{"role": "user", "content": f"Task: {task}\n\n{prompt}"}]})
        messages = result.get("messages", []) if isinstance(result, dict) else []
        if not messages:
            if required:
                raise RuntimeError("Deep Agents returned no messages")
            return fallback()
        content = getattr(messages[-1], "content", messages[-1].get("content", ""))
        if isinstance(content, list):
            return "".join(part.get("text", "") if isinstance(part, dict) else str(part) for part in content).strip()
        return str(content).strip()
    except Exception:
        if required:
            raise
        return fallback()
