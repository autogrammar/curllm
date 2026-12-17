# Ticket 030: Export the orchestrator's own result and config classes from orchestration (STARTER-030)

- **ID**: ticket-030
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Fix Planfile STARTER-030, the real duplicates behind STARTER-004.
`curllm_core.orchestration` exported `StepResult`, `OrchestratorResult` and
`OrchestratorConfig` from `models.py`, while `Orchestrator` used separate
copies in `orchestration/orchestrator/`. As a result:

- `isinstance(result, curllm_core.orchestration.OrchestratorResult)` was False
  for results that `Orchestrator` returned;
- the public `OrchestratorConfig()` defaulted `log_dir` and `screenshot_dir`
  to `logs` and `screenshots`, relative to the current directory, instead of
  the runtime-resolved project directories that `Orchestrator`'s own config
  used.

`models.py` now re-exports the `orchestrator/` classes, so there is one
definition. The other same-name classes in the STARTER-004 report are
distinct implementations and were not changed.

## Acceptance criteria

- [x] AC-01: Public orchestration names are the Orchestrator's classes, and the public config resolves its directories at runtime.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

There are 4 new tests in `tests/test_orchestration_exports.py`. On the previous
`models.py`, 3 of them fail: class identity, `isinstance` and the runtime
directory defaults. All 4 pass with the fix. The existing tests that import
the orchestration package also pass: `test_model_driven_discovery.py` and
`test_v2_functionality.py`, 43 tests in total with the new ones.
