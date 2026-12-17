# Ticket 027: Map the remaining unowned tracked paths to workstreams (STARTER-028)

- **ID**: ticket-027
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Fix Planfile STARTER-028. 149 tracked files had no owning workstream, so
work-start admission rejected any ticket that edits them (seen for `curllm`,
`Makefile` and `captcha/**`, fixed in ticket-023 and ticket-025). Map them as
follows:

- `application`: `curlx`, `curlx_pkg/**`, `dsl/**`, `examples/**`,
  `extension/**`, `flows/**`, `static/**`, `webtest/**`, `tools/**`, the root
  launch scripts and Python/JSON helpers, and the currently tracked generated
  artefacts (`output/**`, `hardcoded_report.*`, `img*.png`, `run-*.md`,
  `test.json`);
- `infrastructure`: `monitoring/**`;
- `integration`: `requirements.txt`;
- `governance`: licence, planning notes and tool configuration
  (`prefact.yaml`, `pyqual.yaml`, `projektor.yaml`, `.projektor/**`, `TODO/**`).

No file is removed. Untracking the generated artefacts is left to the owner.

## Acceptance criteria

- [x] AC-01: Every tracked file except `.planfile` runtime state (STARTER-029) has an owning workstream, and governance validation passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

A coverage scan over `git ls-files` finds 3 unowned files, all `.planfile`
runtime state (STARTER-029), down from 149. 4 files keep the double ownership
they already had: `Dockerfile`, `Dockerfile.dev` and `Dockerfile.test`
(governance and infrastructure) and `pyproject.toml` (governance and
integration). `project/governance-check.sh` passes.
