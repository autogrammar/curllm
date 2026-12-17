# Ticket 029: Split analyze_deps main into report sections (STARTER-007)

- **ID**: ticket-029
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Fix Planfile STARTER-007, which flagged `scripts/analyze_deps.py` as a
hotspot: `main()` had cyclomatic complexity 17. It is now split into one helper
per report section (`_print_banner`, `_print_external_dependencies`,
`_print_logging_candidates`, `_print_large_files`,
`_print_dependency_analysis`, `_print_logs_package`, `_print_recommendations`)
plus `_collect_core_stats`. `main()` only calls them in order. The unused
`import sys` is removed. The analysis and the report text are unchanged.

## Acceptance criteria

- [x] AC-01: `main()` is below CC 6 and the script output is byte-identical to the previous version.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

`python3 scripts/analyze_deps.py` was run on the same tree before and after the
change. The 541-line outputs are identical (`cmp`). radon: `main` dropped from
17 to below 6, and the highest remaining function is `extract_imports` (11,
unchanged). `ruff --select F,E9` is clean; before the change it reported one
F401, for `sys`. `tests/**` belongs to another workstream, so this
governance-owned script keeps the output comparison as its evidence.
