# Ticket 025: Map the captcha package to the application workstream

- **ID**: ticket-025
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Prerequisite for STARTER-009 (`_parse_actions_from_llm` in
`captcha/playwright_bql_framework.py`, cyclomatic complexity 19). The shipped
`captcha` package (listed in the `pyproject.toml` wheel packages) has no owning
workstream, so work-start admission rejects any ticket that edits it. Map
`captcha/**` to `application`.

## Acceptance criteria

- [x] AC-01: `captcha/**` is owned by `application`, and governance validation passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

`project/governance-check.sh` passes. No other workstream claims `captcha/**`.
