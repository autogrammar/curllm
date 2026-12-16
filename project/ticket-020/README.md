# Ticket 020: Document curllm wheel parity failures in the Logs diagnostic catalog

- **ID**: ticket-020
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-16

## Goal and scope

Document how to resolve wheel parity failures.

## Acceptance criteria

- [x] AC-01: The canonical Logs checker accepts the error catalog and the packaged runtime inventory matches Git.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

The canonical Logs error-adoption command validated one definition and
reported zero findings. The current wheel matched all 509 runtime files.
The wheel built before the packaging fix failed verification with 80 missing
files. The nine targeted tests passed. The repository metadata checker passed.
Host Wellman 0.24.0 still flags linked lease discovery and Planfile binding.
