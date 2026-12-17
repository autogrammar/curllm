# Ticket 024: Fail honestly when the curllm API is missing or returns an error (issue 19)

- **ID**: ticket-024
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: PUBLICATION
- **Created**: 2026-12-17

## Goal and scope

Fix [issue #19](https://github.com/autogrammar/curllm/issues/19). An unrelated
service on port 8000 answered the CLI. Its 404 `{"detail":"Not Found"}` was
printed as a result with exit code 0, so callers treated it as verified output.

- The CLI accepts an API only when `/health` returns HTTP 2xx with the curllm
  body (`status: healthy` and `ollama_host`). This applies to the status check,
  the port fallback and the service start.
- `/api/execute` keeps its HTTP status. A non-2xx status, a non-JSON body, or a
  `detail`, `error` or `success: false` envelope exits 1 with a message on stderr.
- The CLI and the generated `.env` default to port 8020, the server default in
  `curllm_core.config`, instead of 8000.
- `make dev` runs `python -m curllm_core.server`, because `curllm_server.py`
  does not exist.

The aiohttp item from the issue is already resolved: `aiohttp` is a declared
dependency. The suggested systemd unit and autonomy repair are deployment steps
and are not part of this ticket.

## Acceptance criteria

- [x] AC-01: A foreign service on the API port is rejected, and HTTP or envelope errors exit non-zero, while a successful result still exits 0 with JSON on stdout.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

## Verification

`tests/test_cli_api_errors.py` runs the shell CLI against a local fake service,
with a fake `ollama` on PATH. All 5 cases pass. Against the previous script, 4
fail: foreign service, HTTP 404 envelope, HTTP 500 non-JSON and `detail` with
HTTP 200. The success case passes on both. The related suites
(`test_api_server_probe`, `test_health`, `test_cli_commands`) pass, 20 tests in
total. `bash -n curllm` passes.
