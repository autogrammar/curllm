# Ticket 031: Adopt the latest wellmanifest/new-project release (fixes squash receipt verification)

- **ID**: ticket-031
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Adopt wellmanifest/new-project 0.20.176 (`fbb3607d`) through the published
adopter, `goal governance adopt --latest --upgrade`. The managed output is not
edited by hand.

Defects this fixes in 0.20.92:

- The Validator could not record the terminal receipt for PR #38
  (ticket-030), `GOV-TICKET-ACTIVITY-001`. That ticket's allocation had
  appended an index row to the generated `project/TICKETS.md` that main
  already had, so the squash patch-id differed only there. 0.20.176 excludes
  `project/TICKETS.md` from that comparison (`GENERATED_INDEX_PATHSPEC`). As a
  result, ticket-030 still appears active.
- The 0.20.92 pre-commit hook counted only added, modified and renamed paths
  as material, so a change that only deletes a file could not be committed.
  0.20.176 counts deletions too.

Workstream ownership in `.governance/manifest.json` is unchanged. The only
change to `pyproject.toml` is the `[tool.wellmanifest]` pin.

## Acceptance criteria

- [x] AC-01: The repository is on 0.20.176 with no adoption drift, ownership is unchanged, and the governance gates pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
