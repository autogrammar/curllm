"""Regression tests for lightweight discovery and the packaged web client."""
import os
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize("module", ["curllm_web", "curllm_core.cli.web"])
def test_help_needs_no_web_dependencies_or_writable_cwd(tmp_path, module):
    env = dict(os.environ, NO_AUTOUPDATE="1", PYTHONPATH=str(Path(__file__).resolve().parents[1]))
    proc = subprocess.run(
        [sys.executable, "-S", "-m", module, "--help"],
        cwd=tmp_path, env=env, capture_output=True, text=True, timeout=10,
    )
    assert proc.returncode == 0, proc.stderr
    assert "curllm-web status" in proc.stdout
    assert not list(tmp_path.iterdir())


def test_package_exports_and_commands(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    from curllm_web import app, main
    from curllm_web.app import app as actual
    from curllm_web.server import server_manager

    assert app is actual
    # Block real start/stop even if dispatch changes to an early-bound import.
    monkeypatch.setattr(app, "run", lambda **kwargs: pytest.fail("live server"))
    monkeypatch.setattr(server_manager, "is_running", lambda: False)
    monkeypatch.setattr(server_manager, "save_pid", lambda: pytest.fail("PID write"))
    for number, name in enumerate(("start_server", "show_status", "restart_server", "stop_server"), 1):
        monkeypatch.setattr(server_manager, name, lambda result=number: result)
    for expected, cmd in enumerate(("start", "status", "restart", "stop"), 1):
        monkeypatch.setattr(sys, "argv", ["curllm-web", cmd])
        assert main() == expected
    monkeypatch.setattr(sys, "argv", ["curllm-web"])
    assert main() == 1


def test_landing_page_selects_only_missing_index_fallback(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    from jinja2 import DictLoader, TemplateNotFound
    from curllm_web.app import app

    loader = DictLoader({})
    monkeypatch.setattr(app.jinja_env, "loader", loader)
    monkeypatch.setattr(app.jinja_env, "cache", None)
    monkeypatch.setitem(app.config, "TESTING", True)
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b'href="/health"' in response.data
    assert client.get("/health").json["status"] == "ok"
    loader.mapping["index.html"] = "installed"
    assert client.get("/").data == b"installed"
    loader.mapping["index.html"] = '{% include "broken.html" %}'
    with pytest.raises(TemplateNotFound, match="broken.html"):
        client.get("/")


@pytest.mark.parametrize("first", ["from curllm_web import app", "from curllm_web.app import app"])
def test_flask_export_is_independent_of_import_order(tmp_path, first):
    env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1]))
    code = "\n".join([
        first,
        "from curllm_web import app as public",
        "from curllm_web.app import app as actual",
        "assert public is actual is app",
        "assert public.test_client().get('/health').status_code == 200",
    ])
    subprocess.run([sys.executable, "-c", code], cwd=tmp_path, env=env, check=True, timeout=15)
