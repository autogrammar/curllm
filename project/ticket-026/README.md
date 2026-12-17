# Ticket 026: Reduce _parse_actions_from_llm complexity with characterization tests (STARTER-009)

- **ID**: ticket-026
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Planfile STARTER-009 flagged `_parse_actions_from_llm` in
`captcha/playwright_bql_framework.py` at cyclomatic complexity 19 (limit 15).
Characterization tests come first. They cover list passthrough, non-text input,
plain and fenced arrays, arrays inside prose, brackets and escaped quotes inside
strings, nested arrays, an invalid array followed by a valid one, non-array JSON
and stray closing brackets. The parser is then split into helpers with
unchanged behaviour.

## Acceptance criteria

- [x] AC-01: `_parse_actions_from_llm` and every new helper are below complexity 15, and the characterization tests pass before and after the change.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

radon: `_parse_actions_from_llm` 19 → 6. The helpers are
`_top_level_array_slices` 13, `_strip_code_fences` 4 and `_load_json_list` 3.
The 18 characterization tests pass on the previous implementation and on the
refactored one. The module's ruff findings are unchanged (1 pre-existing).
