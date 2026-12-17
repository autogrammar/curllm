"""Data models for orchestrator.

The orchestrator defines these classes in ``orchestration/orchestrator/``.
They are re-exported here so that ``curllm_core.orchestration`` and the
``Orchestrator`` share one definition: results pass ``isinstance`` checks
against the public names, and the public config resolves its log and
screenshot directories at runtime.
"""

from curllm_core.orchestration.orchestrator.orchestrator_config import OrchestratorConfig
from curllm_core.orchestration.orchestrator.orchestrator_result import OrchestratorResult
from curllm_core.orchestration.orchestrator.step_result import StepResult

__all__ = ["StepResult", "OrchestratorResult", "OrchestratorConfig"]
