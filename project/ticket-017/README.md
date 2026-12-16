# Ticket 017: Restore curllm wheel package discovery and verify runtime files

- **ID**: ticket-017
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-16

## Goal and scope

Repair the installable distribution used by Cotutorial and verify packaged Python and runtime data against the Git index. Keep CDP development and release publication separate.

## Acceptance criteria

- [x] AC-01: Both the direct wheel and a wheel built from the source distribution contain all tracked runtime modules and declared assets without tests, backups or local configuration.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

The previous wheel omitted 74 Python modules and six runtime assets.
A direct wheel and the wheel rebuilt from the sdist both matched all 509
tracked runtime files byte for byte. An isolated install under Python 3.13
resolved all six console script modules and served HTTP 200 on the Flask
test client's /health route. The source checkout lacks the forms and web
index templates, so this check does not attest those pages.
