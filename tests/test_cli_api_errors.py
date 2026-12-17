"""Regression tests for issue #19: the curllm CLI must fail honestly.

The shell CLI runs against a local fake service. A fake `ollama` binary on
PATH satisfies the model check, so no real service is started or required.
"""
import json
import os
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "curllm"
MODEL = "test-model:1b"

pytestmark = pytest.mark.skipif(
    shutil.which("jq") is None or shutil.which("curl") is None,
    reason="the shell CLI requires curl and jq",
)

CURLLM_HEALTH = (200, {"status": "healthy", "model": MODEL, "ollama_host": "x", "version": "1.0.0"})
FOREIGN_404 = (404, {"detail": "Not Found"})


def _serve(routes):
    # The same fake answers the Ollama tags probe, so check_services passes it.
    routes = {"/api/tags": (200, {"models": [{"name": MODEL}]}), **routes}

    class Handler(BaseHTTPRequestHandler):
        def _reply(self):
            status, body = routes.get(self.path, (404, {"detail": "Not Found"}))
            raw = body.encode() if isinstance(body, str) else json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            self._reply()

        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self._reply()

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


@pytest.fixture
def run_cli(tmp_path):
    servers = []
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    ollama = bin_dir / "ollama"
    ollama.write_text(f"#!/bin/sh\necho 'NAME ID SIZE'\necho '{MODEL} abc 1GB'\n")
    ollama.chmod(0o755)

    def run(health, execute):
        api = _serve({"/health": health, "/api/execute": execute})
        servers.append(api)
        base = f"http://127.0.0.1:{api.server_address[1]}"
        env = {
            **os.environ,
            "PATH": f"{bin_dir}:{os.environ['PATH']}",
            "CURLLM_API_HOST": base,
            "CURLLM_OLLAMA_HOST": base,
            "CURLLM_MODEL": MODEL,
        }
        return subprocess.run(
            ["bash", str(CLI), "https://example.com", "-d", "extract the title"],
            cwd=tmp_path, env=env, capture_output=True, text=True, timeout=60,
        )

    yield run
    for server in servers:
        server.shutdown()


def test_foreign_service_on_api_port_is_not_the_curllm_api(run_cli):
    result = run_cli(FOREIGN_404, (200, {"success": True}))
    assert result.returncode == 1
    assert "curllm API server is not running" in result.stdout + result.stderr


def test_http_error_envelope_exits_nonzero(run_cli):
    result = run_cli(CURLLM_HEALTH, FOREIGN_404)
    assert result.returncode == 1
    assert "HTTP 404" in result.stderr


def test_non_json_server_error_exits_nonzero(run_cli):
    result = run_cli(CURLLM_HEALTH, (500, "Internal Server Error"))
    assert result.returncode == 1
    assert "HTTP 500" in result.stderr


def test_detail_envelope_with_ok_status_exits_nonzero(run_cli):
    result = run_cli(CURLLM_HEALTH, (200, {"detail": "Not Found"}))
    assert result.returncode == 1


def test_successful_result_exits_zero(run_cli):
    payload = {"success": True, "result": {"title": "Example"}}
    result = run_cli(CURLLM_HEALTH, (200, payload))
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == payload
