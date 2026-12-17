"""The public orchestration names must be the classes the Orchestrator uses."""

import curllm_core.orchestration as orchestration
from curllm_core.orchestration import models
from curllm_core.orchestration.orchestrator import orchestrator as impl
from curllm_core.orchestration.orchestrator.orchestrator_config import (
    default_log_dir,
    default_screenshot_dir,
)


def test_public_classes_are_the_orchestrator_classes():
    assert orchestration.StepResult is impl.StepResult
    assert orchestration.OrchestratorResult is impl.OrchestratorResult
    assert orchestration.OrchestratorConfig is impl.OrchestratorConfig


def test_models_module_reexports_the_same_classes():
    assert models.StepResult is orchestration.StepResult
    assert models.OrchestratorResult is orchestration.OrchestratorResult
    assert models.OrchestratorConfig is orchestration.OrchestratorConfig


def test_orchestrator_result_is_instance_of_public_name():
    result = impl.OrchestratorResult(success=True, command="noop")
    assert isinstance(result, orchestration.OrchestratorResult)
    step = impl.StepResult(step_index=0, step_type="navigate", success=True)
    assert isinstance(step, orchestration.StepResult)


def test_public_config_resolves_runtime_directories():
    config = orchestration.OrchestratorConfig()
    assert config.log_dir == default_log_dir()
    assert config.screenshot_dir == default_screenshot_dir()
