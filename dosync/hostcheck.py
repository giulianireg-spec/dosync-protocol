"""Host header check: the defence against DNS rebinding.

The hub listens on 127.0.0.1 by default and the compose file publishes it on
loopback, but neither stops a web page open on the same computer. The page
points a name it controls at 127.0.0.1 (DNS rebinding) and the browser then
lets it talk to the hub as if it were that name, token and all — with the
public demo token, it could fire intents as an agent. What the browser cannot
fake is the Host header: it carries the attacker's name, not ours.

So every HTTP request and WebSocket handshake must name this machine:
localhost, a loopback address, one of the machine's own addresses, or its
host name. Anything else gets 400 (HTTP) or a refused handshake (WebSocket).
The hub app and HubServer.kt do the same.

DOSYNC_ALLOWED_HOSTS adds names, comma-separated: a container sees its own
addresses, not the host's, so a hub published on the network from Docker needs
the address phones use (``DOSYNC_ALLOWED_HOSTS=192.168.1.20``). ``*`` turns the
check off; the operator chooses that, nothing in a request can.

Starlette's TrustedHostMiddleware is not used because it splits the header at
the first colon, which breaks bracketed IPv6 ("[::1]:47200").
"""

from __future__ import annotations

import os
import socket
import time

from starlette.responses import PlainTextResponse

_ALWAYS = {"localhost", "127.0.0.1", "::1"}
_TTL = 60.0
_cache: tuple[float, frozenset[str]] = (0.0, frozenset())


def host_of(header: str) -> str:
    """The host part of a Host header, lowercased, without port or brackets."""
    h = header.strip().lower()
    if h.startswith("["):
        end = h.find("]")
        return h[1:end] if end > 0 else ""
    if h.count(":") == 1:
        h = h.split(":", 1)[0]
    return h.rstrip(".")


def _primary(family: int, probe: str) -> set[str]:
    # connect() on UDP sends nothing: it only asks the kernel which address it
    # would use to reach `probe`.
    try:
        with socket.socket(family, socket.SOCK_DGRAM) as s:
            s.connect((probe, 9))
            return {s.getsockname()[0].split("%")[0].lower()}
    except OSError:
        return set()


def machine_names() -> frozenset[str]:
    """This machine's names and addresses (refreshed every minute: DHCP moves them)."""
    global _cache
    now = time.monotonic()
    if now - _cache[0] < _TTL and _cache[1]:
        return _cache[1]
    names: set[str] = set()
    try:
        hn = socket.gethostname().lower()
        if hn:
            names |= {hn, hn.split(".")[0] + ".local", hn.split(".")[0]}
        for info in socket.getaddrinfo(hn, None):
            names.add(str(info[4][0]).split("%")[0].lower())
    except OSError:
        pass
    names |= _primary(socket.AF_INET, "192.0.2.1")
    names |= _primary(socket.AF_INET6, "2001:db8::1")
    _cache = (now, frozenset(names))
    return _cache[1]


def _extra() -> set[str]:
    raw = os.environ.get("DOSYNC_ALLOWED_HOSTS", "")
    return {host_of(x) if x.strip() != "*" else "*" for x in raw.split(",") if x.strip()}


def host_allowed(header: str | None) -> bool:
    extra = _extra()
    if "*" in extra:
        return True
    if not header:
        return False
    h = host_of(header)
    if not h:
        return False
    return h in _ALWAYS or h in extra or h in machine_names()


class HostCheckMiddleware:
    """Pure ASGI, so it also covers the WebSocket handshake."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] in ("http", "websocket"):
            header = None
            for k, v in scope.get("headers") or []:
                if k == b"host":
                    header = v.decode("latin-1")
                    break
            if not host_allowed(header):
                if scope["type"] == "http":
                    await PlainTextResponse("Invalid host header", status_code=400)(scope, receive, send)
                else:
                    await receive()  # websocket.connect
                    await send({"type": "websocket.close", "code": 1008})
                return
        await self.app(scope, receive, send)
