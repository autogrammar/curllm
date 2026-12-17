# Ticket 028: Stop tracking Planfile runtime state and ignore scripts/__pycache__ (STARTER-029)

- **ID**: ticket-028
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Fix Planfile STARTER-029. `.gitignore` already ignores `/.planfile/*`
(except `integrations.oql.planfile.yaml`), but `.planfile/config.yaml`,
`.planfile/sprints/current.yaml` and `current.yaml.lock` were tracked before
that rule, so every `planfile ticket` update left the primary checkout dirty
and blocked work-start admission. They are removed from the index only; the
files stay on disk and are now ignored. `.planfile/**` is owned by governance.

`!scripts/**` also re-included `scripts/__pycache__/`, so running any helper
script left untracked bytecode in the primary checkout and in worktrees.
`scripts/**/__pycache__/` is now ignored after that rule.

## Acceptance criteria

- [x] AC-01: After the change, a Planfile update and a run of a scripts/ helper leave `git status` clean, and governance validation passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
