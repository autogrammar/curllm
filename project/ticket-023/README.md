# Ticket 023: Map the curllm CLI scripts and Makefile to the application workstream

- **ID**: ticket-023
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Prerequisite for [issue #19](https://github.com/autogrammar/curllm/issues/19).
The root CLI scripts `curllm` and `curllm-smart` and the `Makefile` have no
owning workstream, so work-start admission rejects any ticket that edits them.
Map these three exact paths to `application`, which already owns the Python
packages they drive (`curllm_core/**`, `curllm_server/**`).

## Acceptance criteria

- [x] AC-01: `curllm`, `curllm-smart` and `Makefile` are owned by `application`, and governance validation passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

`project/governance-check.sh` passes. No other workstream claims these paths.
