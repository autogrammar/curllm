# Ticket 022: Retire the curllm metadata trigger after verified central sync

- **ID**: ticket-022
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Remove the failing `Trigger org metadata sync` workflow. It dispatched to
semcod/.github with an `ORG_SYNC_PAT` that autogrammar/curllm does not have, so
every push to main failed with "Parameter token or opts.auth is required"
([run 49918649920](https://github.com/autogrammar/curllm/actions/runs/49918649920)).
The central coordinator now manages curllm
([semcod/.github#8](https://github.com/semcod/.github/pull/8)). Document that in README.

## Acceptance criteria

- [x] AC-01: Central target-only dry-run, apply and API readback for
  autogrammar/curllm succeed before the consumer trigger is removed.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

semcod/.github#8 was merged by the independent Validator (e829439). The central
dry-run ([run 49999799710](https://github.com/semcod/.github/actions/runs/49999799710))
proposed an unchanged description and no homepage change. The [apply run](https://github.com/semcod/.github/actions/runs/49999919939)
succeeded with 0 failures. An API readback showed the added `autogrammar`,
`browser` and `automation` topics, all existing topics preserved, and the
description and homepage unchanged.
