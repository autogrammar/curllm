"""Regression tests for lazy submodule loading in ``curllm_core`` (STARTER-022)."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import curllm_core

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_cold_import_is_fast_and_does_not_load_heavy_submodules():
    code = (
        "import json, sys, time; "
        "t0 = time.perf_counter(); "
        "import curllm_core; "
        "elapsed = time.perf_counter() - t0; "
        "heavy = [m for m in ("
        "'curllm_core.server', 'curllm_core.executor', 'curllm_core.llm_factory', "
        "'curllm_core.streamware', 'curllm_core.v1', 'curllm_core.v2'"
        ") if m in sys.modules]; "
        "print(json.dumps({'elapsed': elapsed, 'heavy': heavy}))"
    )
    proc = subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(proc.stdout.strip().splitlines()[-1])
    assert payload["elapsed"] < 0.5, f"Cold import took {payload['elapsed']:.3f}s"
    assert payload["heavy"] == []


def test_lazy_attribute_resolution_and_dir():
    from curllm_core import Config, config

    assert curllm_core.Config is Config
    assert curllm_core.config is config
    exposed = dir(curllm_core)
    for symbol in curllm_core.__all__:
        assert symbol in exposed


def test_unknown_attribute_raises_attribute_error():
    try:
        getattr(curllm_core, "nonexistent_attr_xyz")
    except AttributeError as exc:
        assert "nonexistent_attr_xyz" in str(exc)
    else:
        raise AssertionError("Expected AttributeError for unknown symbol")
