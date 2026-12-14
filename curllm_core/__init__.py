"""
curllm_core package: reusable modules for curllm server and executor

API Versions:
    v1 - Legacy implementations with hardcoded selectors (deprecated)
    v2 - LLM-driven implementations (recommended for new code)

Usage:
    # New code - use v2
    from curllm_core.v2 import LLMFormOrchestrator, llm_form_fill

    # Legacy code - use v1
    from curllm_core.v1 import FormOrchestrator, deterministic_form_fill
"""
from __future__ import annotations

import importlib
from typing import Dict, Optional, Tuple

_LAZY_IMPORTS: Dict[str, Tuple[str, Optional[str]]] = {
    "Config": (".config", "Config"),
    "config": (".config", "config"),
    "CurllmExecutor": (".executor", "CurllmExecutor"),
    "LLMConfig": (".llm_config", "LLMConfig"),
    "LLMPresets": (".llm_config", "LLMPresets"),
    "setup_llm": (".llm_factory", "setup_llm"),
    "create_llm_client": (".llm_factory", "create_llm_client"),
    "app": (".server", "app"),
    "run_server": (".server", "run_server"),
    "streamware": (".streamware", None),
    "v1": (".v1", None),
    "v2": (".v2", None),
}


def __getattr__(name: str):
    """Lazily resolve exported symbols only when accessed."""
    spec = _LAZY_IMPORTS.get(name)
    if spec is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attr_name = spec
    module = importlib.import_module(module_name, __name__)
    value = module if attr_name is None else getattr(module, attr_name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    """Expose static globals alongside lazily loaded public symbols."""
    return sorted(set(globals()) | set(__all__))


__all__ = [
    # Core
    "Config",
    "config",
    "CurllmExecutor",
    "LLMConfig",
    "LLMPresets",
    "setup_llm",
    "create_llm_client",
    "app",
    "run_server",
    "streamware",
    # Versioned APIs
    "v1",
    "v2",
]
