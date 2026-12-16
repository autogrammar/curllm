# curllm diagnostics

[The error catalog](catalog.json) maps failure messages to troubleshooting steps.
Use [CURLLM-PACKAGE-001](codes/CURLLM-PACKAGE-001.md) when
`operations/check_wheel.py` reports `failed distribution parity`.
The code identifies this runbook. The checker prints the affected paths and file
classifications directly.

Distribution parity covers tracked runtime files. A resource absent from both
Git and the wheel needs a separate application test. For Flask, test the actual
route that renders the template even when the health endpoint responds.
