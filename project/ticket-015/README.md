# Ticket 015: Lazy-load curllm_core submodules in __init__.py to cut cold import under 0.5s (STARTER-022)

- **ID**: ticket-015
- **Owner**: antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-14

## Goal and scope

Replace eager submodule imports in `curllm_core/__init__.py` (`config`, `executor`, `server`, `llm_config`, `llm_factory`, `streamware`, `v1`) with lazy PEP 562 `__getattr__` + `__dir__` resolution via `_LAZY_IMPORTS` (`STARTER-022`), cutting cold `import curllm_core` time below `0.5s` and preventing unnecessary startup dependencies such as `flask`/`aiohttp` from loading on package import.

## Acceptance criteria

- [x] AC-01: Fresh `import curllm_core` loads in `< 0.5s` without importing `server`, `executor`, `llm_factory`, `streamware`, `v1`, or `v2` into `sys.modules`.
- [x] AC-02: All symbols in `__all__` remain lazily importable, cached in module globals on first access, and discoverable via `dir(curllm_core)`.
- [x] AC-03: Unknown attributes raise `AttributeError` cleanly and `./project/governance-check.sh` passes (`GOV-PASS`).

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
