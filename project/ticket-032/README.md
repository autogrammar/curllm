# Ticket 032: Fix undefined names and the broken submit import in curllm_core (STARTER-032)

- **ID**: ticket-032
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Fix Planfile STARTER-032. `ruff --select F821` found 26 undefined names in 13
`curllm_core` modules, left behind when they were split into smaller files:

- 11 LLM modules used `logger` without defining it. Each logging call, often
  inside an `except` block, raised `NameError`, which replaced the original
  error or the fallback result.
- `streamware/components/extraction/extractor.py` used `re` without
  importing it.
- `submit_form_llm()` used `LLMSubmitDetector` and `LLMSuccessEvaluator`
  without importing them, and imported `capture_page_state` from `.submit`,
  which does not exist, instead of `..submit`. As a result, it always failed.

This change adds the missing imports and corrects the relative import.
`curllm_core/form_fill.py` still reports F821, but the `form_fill/` package
shadows it, so it is never imported and is left as it is.

## Acceptance criteria

- [x] AC-01: ruff F821 is clean for the 13 modules, and `submit_form_llm()` plus two logging fallback paths work.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

There are 16 new tests in `tests/test_undefined_names.py`: one name check per
module, an end-to-end `submit_form_llm()` run with a fake page, a field
analyzer whose LLM raises, and a hierarchical planner decision that is logged.
All 16 fail on the previous code and pass with the fix. The existing related
suites (form components, streamware, hierarchical bypass, lazy init, v2
imports, currency, v2 functionality) pass: 124 tests.
