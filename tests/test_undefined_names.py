"""Regression tests for names that were used without being imported (STARTER-032)."""

import asyncio
import importlib
import logging
import re

import pytest

LOGGER_MODULES = [
    "curllm_core.extraction.extractor_llm.llm_extractor",
    "curllm_core.form_fill_llm._extract_values_with_llm",
    "curllm_core.hierarchical.planner_llm.llm_hierarchical_planner",
    "curllm_core.orchestrators.auth_llm.llm_auth_orchestrator",
    "curllm_core.orchestrators.ecommerce_llm.llme_commerce_orchestrator",
    "curllm_core.orchestrators.form_llm.llm_form_orchestrator",
    "curllm_core.orchestrators.social_llm.llm_social_orchestrator",
    "curllm_core.streamware.components.decision_llm.llm_action_planner",
    "curllm_core.streamware.components.decision_llm.llm_field_analyzer",
    "curllm_core.streamware.components.form.submit_llm.llm_submit_detector",
    "curllm_core.streamware.components.form.submit_llm.llm_success_evaluator",
]


@pytest.mark.parametrize("module_name", LOGGER_MODULES)
def test_module_defines_logger(module_name):
    module = importlib.import_module(module_name)
    assert isinstance(module.logger, logging.Logger)


def test_streamware_extractor_imports_re():
    module = importlib.import_module("curllm_core.streamware.components.extraction.extractor")
    assert module.re is re


def test_submit_form_llm_imports_its_collaborators():
    module = importlib.import_module("curllm_core.streamware.components.form.submit_llm.submit_form_llm")
    from curllm_core.streamware.components.form.submit_llm import LLMSubmitDetector, LLMSuccessEvaluator

    assert module.LLMSubmitDetector is LLMSubmitDetector
    assert module.LLMSuccessEvaluator is LLMSuccessEvaluator


class _FakePage:
    def __init__(self):
        self.clicked = []

    async def click(self, selector):
        self.clicked.append(selector)

    async def wait_for_timeout(self, _ms):
        return None


def test_submit_form_llm_runs_end_to_end(monkeypatch):
    from curllm_core.streamware.components.form import submit as submit_module
    from curllm_core.streamware.components.form.submit_llm import (
        LLMSubmitDetector,
        LLMSuccessEvaluator,
        submit_form_llm,
    )

    states = iter([{"url": "before"}, {"url": "after"}])

    async def fake_capture(_page):
        return next(states)

    async def fake_find(self, page, form_selector, instruction):
        return {"selector": "#send", "text": "Send"}

    async def fake_evaluate(self, before, after, instruction):
        return {"success": before != after, "reason": "url changed"}

    monkeypatch.setattr(submit_module, "capture_page_state", fake_capture)
    monkeypatch.setattr(LLMSubmitDetector, "find_submit_button", fake_find)
    monkeypatch.setattr(LLMSuccessEvaluator, "evaluate_submission", fake_evaluate)

    page = _FakePage()
    result = asyncio.run(submit_form_llm(page, llm=None, instruction="send the form"))

    assert page.clicked == ["#send"]
    assert result["success"] is True
    assert result["button"]["selector"] == "#send"


class _FailingLLM:
    async def ainvoke(self, _prompt):
        raise RuntimeError("model unavailable")


def test_field_analyzer_falls_back_when_llm_fails():
    from curllm_core.streamware.components.decision_llm.llm_field_analyzer import LLMFieldAnalyzer

    analyzer = LLMFieldAnalyzer(_FailingLLM())
    instruction = "Fill with name John, email john@test.com"
    result = asyncio.run(analyzer.extract_fields_from_instruction(instruction, [{"name": "email"}]))

    assert result == analyzer._extract_fields_heuristic(instruction)


def test_hierarchical_planner_logs_its_decision(monkeypatch, caplog):
    from curllm_core.hierarchical.planner_llm.llm_hierarchical_planner import LLMHierarchicalPlanner

    planner = LLMHierarchicalPlanner(llm=object())

    async def simple(self, instruction, page_context):
        return True

    monkeypatch.setattr(LLMHierarchicalPlanner, "_is_simple_task_llm", simple)
    with caplog.at_level(logging.INFO):
        decided = asyncio.run(planner.should_use_hierarchical("open the page", {}))

    assert decided is False
    assert "Bypassing hierarchical" in caplog.text
