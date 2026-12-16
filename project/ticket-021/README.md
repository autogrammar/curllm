# Ticket 021: Track the Planfile completion queue configuration

- **ID**: ticket-021
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-16

## Goal and scope

Track the repository binding and enable Planfile to queue future GitHub completions.

## Acceptance criteria

- [x] AC-01: A clean checkout resolves this GitHub binding and a new opted-in completion is queued locally. Reviewed curllm history contributes zero recovery jobs.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

The local curllm retry preview found zero eligible historical jobs after
reconciling completed tickets against their issue and pull request history.
An isolated Planfile store using this configuration queued a new eligible
completion once and listed it in a scoped dry run. Wellman reported zero
errors with the current linked-worktree authority checker.
