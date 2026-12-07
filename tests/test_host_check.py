"""DNS rebinding: requests must name this machine in their Host header.

A page open on the same computer can point a name it controls at 127.0.0.1 and
reach the hub through the browser. The Host header still carries that name, so
the hub refuses it — HTTP and WebSocket alike (audit round 2, P1).
"""

import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from dosync import hostcheck
from dosync.hostcheck import host_allowed, host_of
from dosync.server import app


@pytest.fixture
def strict(monkeypatch):
    monkeypatch.delenv("DOSYNC_ALLOWED_HOSTS", raising=False)


def test_host_of_strips_port_and_brackets():
    assert host_of("LocalHost:47200") == "localhost"
    assert host_of("[::1]:47200") == "::1"
    assert host_of("[::1]") == "::1"
    assert host_of("127.0.0.1") == "127.0.0.1"
    assert host_of("hub.local.") == "hub.local"
    assert host_of("[broken") == ""


def test_loopback_and_machine_names_pass_others_do_not(strict, monkeypatch):
    monkeypatch.setattr(hostcheck, "machine_names", lambda: frozenset({"192.168.1.20", "mypi", "mypi.local"}))
    for ok in ("localhost:47200", "127.0.0.1:47200", "[::1]:47200", "192.168.1.20:47200", "mypi.local:47200"):
        assert host_allowed(ok), ok
    for bad in ("evil.example:47200", "127.0.0.1.evil.example", "", None, "[::1"):
        assert not host_allowed(bad), bad


def test_operator_can_add_names_or_turn_it_off(strict, monkeypatch):
    monkeypatch.setattr(hostcheck, "machine_names", lambda: frozenset())
    assert not host_allowed("192.168.1.20:47200")
    monkeypatch.setenv("DOSYNC_ALLOWED_HOSTS", "192.168.1.20, hub.example")
    assert host_allowed("192.168.1.20:47200")
    assert host_allowed("HUB.example")
    assert not host_allowed("evil.example")
    monkeypatch.setenv("DOSYNC_ALLOWED_HOSTS", "*")
    assert host_allowed("evil.example")


def test_server_refuses_a_rebound_name_over_http(strict):
    client = TestClient(app)
    r = client.get("/v1/status", headers={"host": "evil.example:47200"})
    assert r.status_code == 400
    assert client.get("/v1/status", headers={"host": "localhost:47200"}).status_code == 200
    assert client.get("/v1/status", headers={"host": "[::1]:47200"}).status_code == 200


def test_server_refuses_a_rebound_name_over_websocket(strict):
    client = TestClient(app)
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect("/ws?token=x", headers={"host": "evil.example"}) as ws:
            ws.receive_text()


def test_machine_names_include_loopback_free_real_addresses():
    names = hostcheck.machine_names()
    assert isinstance(names, frozenset)
    assert "evil.example" not in names
