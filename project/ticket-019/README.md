# Ticket 019: Reduce curllm-web startup work and restore the missing index response

- **ID**: ticket-019
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-16

## Goal and scope

Keep CLI help independent of web server imports and provide a read-only landing page when the index template is absent.

## Acceptance criteria

- [x] AC-01: CLI help loads no server or Flask and creates no runtime directories. The default root responds, a supplied index takes precedence and errors in nested templates remain visible.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

Nine focused tests passed including both Flask import orders. The installed
wheel matched 509 runtime files. Its Flask test client returned HTTP 200 on
both the missing-template notice and health routes.

Ten alternating pairs of fresh processes with update checks disabled produced
identical help text. Median wall time for the installed curllm-web help command
fell from 313.3 ms to 63.3 ms. Cotutorial recorded 20 UriBus intervals and
semcod/bottlenecks measured all 20. This measures CLI discovery only.
