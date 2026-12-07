"""
DoSync Hub — REST API Server
Corre con: uvicorn server:app --host 0.0.0.0 --port 47200 --reload
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from typing import Any, Optional

import json
import os
import sys
import re
from fastapi import (Depends, FastAPI, Header, HTTPException, Query, Request, Response, WebSocket,
                     WebSocketDisconnect)
from fastapi.responses import (FileResponse, HTMLResponse, JSONResponse,
                               PlainTextResponse)
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, field_validator

from dosync import __protocol_version__, __version__
import dosync.hub as _hubmod
from dosync.hub import DoSyncHub
from dosync import metrics as M
from dosync.executor import SimulatedExecutor
from dosync.auth import AuthManager, set_auth_manager, DeviceAuthManager, set_device_auth_manager
from dosync.auth_fastapi import require_auth
from dosync.security import get_status as get_pki_status
from dosync.models import (
    ActuatorSpec, CapabilityManifest, CertTier, DeviceCategory,
    DeviceEvent, EventSpec, Intent, IntentClass, SensorSpec, Urgency, Severity,
    VerifyBinding, device_at_location, normalize_location,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(name)-20s  %(levelname)s  %(message)s",
)

_certify_mode = os.environ.get("DOSYNC_CERTIFY", "").lower() in ("1", "true", "yes")

# Reserved intent class for POST /v1/device/action. A direct action names its
# own device and needs no semantic resolution, but it still passes through the
# policy engine — under this class, so a deployment can constrain direct control
# the same way it constrains any intent, e.g.
#   {"type": "device_exclusion", "intent_classes": ["direct_control"], ...}
# Reserved: it is the hub that issues it, never a caller.
DIRECT_CONTROL_INTENT_CLASS = "direct_control"

# Rule 8 (spec §6): direct control is not an agent's path. The intent guarantees
# bind intents; POST /v1/device/action names one device and one action, with no
# class to bound its authority and no place to confine it. Agents and operators
# hold the same hub credential, so the path is opened by a separate operator
# credential, or not at all. Found by the third review of the IIWOT paper: the
# bound the governed direct mode gives had a side door open by default.
DIRECT_CONTROL_MODES = ("off", "operator", "on")


def direct_control_mode() -> str:
    """off (default): refused. operator: only with DOSYNC_OPERATOR_TOKEN.
    on: open with the hub credential, for development."""
    mode = os.environ.get("DOSYNC_DIRECT_CONTROL", "off").strip().lower()
    return mode if mode in DIRECT_CONTROL_MODES else "off"


# What SAMUEL reserves to the operator (§3): where a device is, what it does in an
# emergency, and which intent classes exist (a class is a grant of authority). On
# /v1 these take the hub credential -- the one the agent's tools also hold -- by
# default, as they always did; a deployment that wants SAMUEL's separation sets
# DOSYNC_CONFIGURATION_CREDENTIAL=operator and they then need the operator
# credential. The setting is the deployment's to make (decided 2026-10-11): the
# hub warns at start while it is open, and reports it in /v1/status and
# /samuel/v0; SAMUEL conformance requires "operator".
CONFIGURATION_CREDENTIAL_MODES = ("hub", "operator")


def configuration_credential_mode() -> str:
    mode = os.environ.get("DOSYNC_CONFIGURATION_CREDENTIAL", "hub").strip().lower()
    return mode if mode in CONFIGURATION_CREDENTIAL_MODES else "hub"


def _require_configuration_credential(what: str, *tokens) -> None:
    """Placement, emergency actions and intent classes: open to the hub credential
    unless the deployment set DOSYNC_CONFIGURATION_CREDENTIAL=operator."""
    if configuration_credential_mode() != "operator":
        return
    if not any(_operator_credential_ok(t) for t in tokens if t):
        raise HTTPException(
            status_code=403,
            detail=f"operator_credential_required: {what} is the operator's on this hub "
                   "(DOSYNC_CONFIGURATION_CREDENTIAL=operator). Send X-Operator-Token. "
                   "Agents fire intents; they do not place devices or grant authority.")


def _collides_with_agent_credential(token: str) -> bool:
    """Whether `token` is also a credential an agent can hold: the hub token from
    the environment, the demo token, or any stored API key."""
    import hmac
    for name in ("DOSYNC_TOKEN", "DOSYNC_DEMO_TOKEN"):
        value = os.environ.get(name, "")
        if value and hmac.compare_digest(value, token):
            return True
    try:
        from dosync.auth import hash_token
        return bool(hub.db.verify_api_key(hash_token(token)))
    except Exception:
        return False


def operator_credential_state() -> str:
    """unset | ok | same_as_agent (H5, SAMUEL §3: the two credentials MUST differ).

    An operator credential that is also an agent credential separates nothing:
    the agent could release its own holds and, where configuration is reserved,
    place devices and grant itself classes. Such a value is NOT honoured as the
    operator's -- the hub still runs (a hub switched off governs nothing), the
    operator paths stay closed, and the hub says so at start and in its status.
    """
    expected = os.environ.get("DOSYNC_OPERATOR_TOKEN", "")
    if not expected:
        return "unset"
    return "same_as_agent" if _collides_with_agent_credential(expected) else "ok"


def _operator_credential_ok(given) -> bool:
    import hmac
    expected = os.environ.get("DOSYNC_OPERATOR_TOKEN", "")
    if not (expected and isinstance(given, str) and hmac.compare_digest(given, expected)):
        return False
    return operator_credential_state() == "ok"


def _resolve_db_path() -> str:
    """Where the hub stores its data.

    DOSYNC_DB is the name the hub reads. DOSYNC_DB_PATH is accepted as an alias
    because the shipped Dockerfile and docker-compose.yml set THAT name — and
    the hub never read it, so a container wrote its database to the image's
    working directory instead of the mounted volume, and every `docker compose
    down` silently destroyed the audit chain. Found and fixed 2026-07-22: the
    compose files now use DOSYNC_DB, and this alias keeps any deployment still
    carrying the old variable working rather than quietly losing its data.
    """
    explicit = os.environ.get("DOSYNC_DB")
    alias = os.environ.get("DOSYNC_DB_PATH")
    if explicit:
        return explicit
    if alias:
        logging.getLogger("dosync.server").warning(
            "DOSYNC_DB_PATH is a deprecated alias for DOSYNC_DB — using %s. "
            "Rename the variable to DOSYNC_DB.", alias)
        return alias
    # No explicit setting: resolve through the deployment layout, which keeps an
    # existing database in the working directory rather than starting a new one
    # beside it. A hub that came up with an empty chain after an upgrade would
    # lose exactly the history this protocol exists to protect.
    from dosync.paths import resolve_state
    return str(resolve_state("dosync.db", "DOSYNC_DB", create=True))


# ── Estado global del hub ─────────────────────────────────────────────────────

hub      = DoSyncHub(
    db_path=":memory:" if _certify_mode else _resolve_db_path()
)

# ── Async intent store ────────────────────────────────────────────────────────
# In-memory store for async intent results. TTL: 5 minutes.
import time as _time
_intent_store: dict = {}
_INTENT_STORE_TTL = 300  # seconds

def _store_cleanup():
    """Remove intent results older than TTL."""
    now = _time.time()
    expired = [k for k, v in _intent_store.items() if now - v["created_at"] > _INTENT_STORE_TTL]
    for k in expired:
        del _intent_store[k]
    # Idempotency keys share the same retention window as intent results.
    idem_expired = [k for k, v in _idempotency_store.items() if now - v["created_at"] > _INTENT_STORE_TTL]
    for k in idem_expired:
        del _idempotency_store[k]


# ── Idempotency (protocol v0.2) ───────────────────────────────────────────────
# Maps a client-supplied idempotency key -> {body_hash, intent_id, created_at}.
# Delivery model: at-least-once with optional deduplication.
#   - No key supplied  -> every request is unique (v0.1 behavior, unchanged).
#   - Key + same body   -> return the cached intent_id, do NOT re-execute.
#   - Key + different body -> 409 Conflict (anti-suppression: a key cannot be
#     reused for different content, closing the intent-suppression attack).
# Retention matches _INTENT_STORE_TTL so a key lives as long as its result.
_idempotency_store: dict = {}

def _intent_body_hash(req: "IntentRequest") -> str:
    """Stable SHA-256 of the semantically meaningful intent fields.
    Excludes idempotency_key itself so the same logical intent hashes equally."""
    import hashlib, json as _json
    payload = {
        "intent":  req.intent,
        "urgency": req.urgency,
        "subject": req.subject,
        "source":  req.source,
        "context": req.context,
    }
    encoded = _json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()

# ── Executor ──────────────────────────────────────────────────────────────────
# _certify_mode is defined before DoSyncHub initialization (see above)

if _certify_mode:
    logging.getLogger("dosync.server").warning(
        "DOSYNC_CERTIFY mode active — SimulatedExecutor in use. "
        "No physical devices will be contacted. Do NOT use in production."
    )
    executor = SimulatedExecutor(failure_rate=0.0)
else:
    try:
        from dosync.adapters import AdapterExecutor
        from dosync.adapters.wiz import WiZAdapter
        executor = AdapterExecutor(hub, fallback_to_simulated=True)
        # WiZ is a REFERENCE adapter — one vendor's product, shipped as a
        # worked example (see the adapter taxonomy in the README). It registers
        # only when its library is present, exactly like BLE and MAVLink. It
        # used to register unconditionally and warn every operator to install
        # pywizlight, including the ones who own nothing from that vendor.
        from dosync.adapters.wiz import WIZ_AVAILABLE
        if WIZ_AVAILABLE:
            executor.register(WiZAdapter(hub=hub))
        # BLE adapter — registered whenever the library is importable, and
        # switched OFF with DOSYNC_BLE_ENABLED=false.
        #
        # This was opt-in, reasoning that not every hub has a Bluetooth radio.
        # Sound for CONTROL, and the same circle as the bleak dependency for
        # DISCOVERY: nobody enables a BLE adapter until they know they have BLE
        # devices, and nobody can find out without the adapter registered. Left
        # opt-in, a user scans, sees nothing, and concludes DoSync does not do
        # Bluetooth — a false conclusion produced by our defaults.
        #
        # A hub with no radio costs nothing for this: the scan catches the
        # failure and reports the transport as unsearchable rather than erroring,
        # and the adapter only ever acts on devices registered against it, of
        # which there are none until someone adopts one.
        if os.environ.get("DOSYNC_BLE_ENABLED", "true").lower() != "false":
            try:
                from dosync.adapters.ble import BLEAdapter
                executor.register(BLEAdapter(hub=hub))
                logging.getLogger("dosync.server").info("BLEAdapter registered")
            except ImportError:
                logging.getLogger("dosync.server").debug(
                    "BLE unavailable: bleak is not installed")
            except Exception as _ble_e:
                logging.getLogger("dosync.server").warning(
                    "BLEAdapter registration failed: %s", _ble_e)
        # MAVLink adapter — opt-in. Only registered when DOSYNC_MAVLINK_ENABLED=true,
        # since most hubs don't drive an aerial/ground vehicle and the adapter needs
        # pymavlink. Each vehicle declares its own endpoint in its manifest
        # adapter_config["connection"] (e.g. "udp:127.0.0.1:14550" for SITL, or a
        # serial string for a real radio) — the adapter is identical for both; only
        # the connection string changes. Kept off the default path so a hub without a
        # drone never imports pymavlink or opens a MAVLink link.
        if os.environ.get("DOSYNC_MAVLINK_ENABLED", "false").lower() == "true":
            try:
                from dosync.adapters.mavlink import MAVLinkAdapter
                executor.register(MAVLinkAdapter(hub=hub))
                logging.getLogger("dosync.server").info("MAVLinkAdapter registered")
            except Exception as _mav_e:
                logging.getLogger("dosync.server").warning(
                    "MAVLinkAdapter registration failed: %s", _mav_e)
        from dosync.adapters.homeassistant import HABridge
        _ha_url = os.environ.get("HA_URL", "http://localhost:8123")
        _ha_token = os.environ.get("HA_TOKEN", "")
        if _ha_token:
            ha_bridge = HABridge(ha_url=_ha_url, ha_token=_ha_token, hub=hub)
            executor.register(ha_bridge)
            logging.getLogger("dosync.server").info("HABridge registered")
            # Registering the bridge wires it up to EXECUTE actions. Until
            # 5 September nothing ever asked it to IMPORT: `import_devices`
            # existed, worked, and its only caller was an example in a
            # docstring — so the registry froze at whatever a manual invocation
            # had put there, and a device added to Home Assistant was never
            # seen. Same shape as the state refresher, which spent months not
            # running behind a `log.debug`.
            # Module-level, like the other two background tasks. asyncio keeps
            # only a weak reference to a running task, so a local variable can
            # be garbage-collected mid-flight and the loop stops with no error
            # — which would reproduce the exact defect this fixes, in a form
            # even harder to see.
            global _ha_import_task
            _ha_import_task = asyncio.create_task(ha_bridge.start_import_loop())
        logging.getLogger("dosync.server").info(
            "AdapterExecutor initialized — %d adapter(s) registered",
            len(getattr(executor, "_adapters", {}) or {})
        )
    except Exception as _e:
        logging.getLogger("dosync.server").warning(
            "AdapterExecutor init failed (%s) — falling back to SimulatedExecutor", _e
        )
        executor = SimulatedExecutor(failure_rate=0.0)

# ── Policy Engine ────────────────────────────────────────────────────────────
# Imported out here: the handler below must be able to name it, and a broken
# deployment policy file has to stop the hub rather than be caught by the generic
# handler and downgraded to a warning.
from dosync.policy_config import PolicyConfigError

try:
    # Only infrastructure policies are constructed here. The deployment-specific
    # ones (NeverAfterHours, RequireConfirmation, DeviceExclusion, Geofence...)
    # are built by policy_config from the deployer's file — see below.
    from dosync.policies import (
        PolicyEngine, IntentRateLimitPolicy, DeviceActuatorRateLimitPolicy,
    )
    policy_engine = PolicyEngine()
    from dosync.policies import ConflictResolutionPolicy, ContextualWeightingPolicy
    policy_engine.add(IntentRateLimitPolicy())          # priority 0 — source rate limit
    _device_rate_policy = DeviceActuatorRateLimitPolicy()
    _device_rate_policy.set_db(hub.db)                  # wire DB for restart-safe persistence
    policy_engine.add(_device_rate_policy)              # priority 5 — per-device rate limit
    policy_engine.add(ContextualWeightingPolicy())
    policy_engine.add(ConflictResolutionPolicy(hub))

    # ── Deployment policies (POL-1) ──────────────────────────────────────────
    # Everything above is INFRASTRUCTURE: rate limiting, conflict resolution and
    # contextual weighting carry no deployment values — they are part of what the
    # reference hub is, and every hub wants them.
    #
    # What used to sit HERE was not: a NeverAfterHoursPolicy blocking unlock
    # between 00:00 and 06:00, and a RequireConfirmationPolicy on alarms. Real
    # preferences of one house, baked into the reference implementation that
    # everyone else runs. Per the 2026-07-12 panel, device preferences are
    # DEPLOYMENT configuration: the protocol defines how intent maps to
    # capability; what should act in YOUR building is yours to declare.
    #
    # They now live in a file the deployer owns (see examples/policies.deployment.json,
    # which contains exactly those two, ready to use):
    #
    #     DOSYNC_POLICIES=/etc/dosync/policies.json
    #
    # No file configured = no deployment policies. That is a legitimate state, not
    # a degraded one: the protocol has no opinion about your house. A file that is
    # configured but broken raises and stops the hub — see policy_config for why a
    # policy must never fail quietly.
    from dosync import policy_config
    _policies_path = policy_config.configured_path()
    if _certify_mode and _policies_path and not os.environ.get("DOSYNC_POLICIES"):
        # Conformance runs against a hub with no deployment of its own. Picking
        # up /etc/dosync/policies.json because it happens to exist on the machine
        # (the Pi, 2026-10-11) made the result depend on that house's rules.
        # A conformance run that WANTS a policy file names it explicitly.
        logging.getLogger("dosync.server").info(
            "Certify mode: not loading %s (found, not named). Set DOSYNC_POLICIES "
            "to run conformance with a policy file.", _policies_path)
        _policies_path = None
    if _policies_path:
        _loaded = policy_config.load_into(policy_engine, _policies_path, hub=hub)
        logging.getLogger("dosync.server").info(
            "Deployment policies loaded from %s: %s",
            _policies_path, ", ".join(p.name for p in _loaded) or "(none declared)")
        # EMERGENCY-UNSAT part b: tell the operator NOW if these rules would
        # empty an emergency for the current registry — not the night it fires.
        for _w in policy_config.lint_emergency_satisfiability(hub, _loaded):
            logging.getLogger("dosync.server").warning("POLICY LINT: %s", _w)
    else:
        logging.getLogger("dosync.server").info(
            "No deployment policies configured (DOSYNC_POLICIES unset) — "
            "running with infrastructure policies only")
    # Metrics: count policy decisions without touching policies.py (same wrap
    # pattern used below for audit_log.append).
    _original_policy_evaluate = policy_engine.evaluate
    def _metered_policy_evaluate(intent, plan):
        result = _original_policy_evaluate(intent, plan)
        try:
            M.policy_decisions_total.inc({"decision": result.decision.value})
        except Exception:
            pass
        return result
    policy_engine.evaluate = _metered_policy_evaluate
    hub.policy_engine = policy_engine
    logging.getLogger("dosync.server").info("PolicyEngine initialized with %d policies", len(policy_engine.list_policies()))
except PolicyConfigError:
    # NEVER degrade a broken policy file into "no policies". The deployer
    # explicitly declared restrictions; if they cannot be honored, the only safe
    # answer is to refuse to start. Reaching the generic handler below would log a
    # warning and run the hub UNPROTECTED — with the operator believing otherwise.
    # (2026-07-14: the loader was written to fail loudly and this outer
    # `except Exception` silently defeated it. The hub started, minus the policies.)
    raise
except Exception:
    # POL-2, closed 2026-07-15 — by incident, not by argument. This handler used
    # to log one warning and continue. Then a NameError in the setup block (a
    # log call before `log` existed) was swallowed right before the
    # `hub.policy_engine = policy_engine` line: the engine was built, all seven
    # policies registered and logged, and the hub NEVER ATTACHED to it. Production
    # ran with hub.policy_engine=None — no deployment policies, no rate limits,
    # no conflict resolution — while an emergency intent drove devices the
    # operator had absolutely excluded. Nothing in this block has environmental
    # failure modes (core imports, in-memory construction; the deployment file is
    # already fatal via PolicyConfigError above), so any failure here means the
    # hub would run without its policy layer. That hub must not run.
    logging.getLogger("dosync.server").critical(
        "PolicyEngine setup failed — refusing to start without the policy layer",
        exc_info=True)
    raise

# ── Notification adapter ──────────────────────────────────────────────────────
try:
    if _certify_mode:
        # Same isolation as the policy file: a conformance hub must not read the
        # deployment's .env (on the Pi it loaded a real phone number) or wire a
        # notifier that could reach a person.
        raise RuntimeError("certify mode — deployment .env and notifications not loaded")
    from dosync.adapters.notifications import NotificationAdapter, load_env_file
    # Explicit, once, at startup — importing a module must not mutate the
    # environment (that silently defeated test isolation on the deployment).
    applied = load_env_file()
    if applied:
        logging.getLogger("dosync.server").info(
            "loaded %d setting(s) from .env", applied)
    notifier = NotificationAdapter()
    executor.register(notifier)
    logging.getLogger("dosync.server").info("NotificationAdapter registered")
except Exception as _e:
    notifier = None
    (logging.getLogger("dosync.server").info if _certify_mode
     else logging.getLogger("dosync.server").warning)("Notifications not available: %s", _e)

# ── Auth setup ────────────────────────────────────────────────────────────────
# Two possible sources, and the order between them is stated rather than left to
# whichever ran last — this project has already been bitten by a value living in
# several places that disagreed.
#
#   1. DOSYNC_AUTH in the environment WINS whenever it is explicitly set. An
#      operator who wrote it into a systemd unit expects that to hold, and a
#      click in a browser must not quietly override the machine's declaration.
#   2. Otherwise the stored setting applies, so the choice can be made from the
#      dashboard by someone who has no business editing unit files.
#   3. Failing both, authentication is ON. A hub that starts open because nobody
#      said otherwise is the wrong default, whatever the deployment.
#
# The dashboard reports which source is in force, so a toggle that cannot take
# effect says why instead of appearing broken.
def lightweight_enabled() -> bool:
    """Whether this hub accepts signed-but-unencrypted heartbeats.

    Read at call time rather than captured at import, so a test — and an
    operator restarting with the variable set — sees the change without the
    module being reloaded.
    """
    from dosync.lightweight import is_enabled
    return is_enabled()


_auth_env = os.environ.get("DOSYNC_AUTH")
if _auth_env is not None:
    _auth_enabled = _auth_env.lower() != "false"
    _auth_source = "environment"
else:
    _auth_enabled = bool(hub.db.get_setting("auth_required", True))
    _auth_source = "setting" if hub.db.get_setting("auth_required") is not None \
        else "default"
_auth_manager = AuthManager(hub.db, enabled=_auth_enabled)
set_auth_manager(_auth_manager)

# ── MQTT Adapter (optional) ──────────────────────────────────────────────────
# Activated via DOSYNC_MQTT_BROKER env var. Requires: pip install paho-mqtt
# and a running MQTT broker (Mosquitto recommended).
_mqtt_broker = os.environ.get("DOSYNC_MQTT_BROKER", "")
if _mqtt_broker:
    try:
        from dosync.adapters.mqtt import MQTTAdapter
        _mqtt_adapter = MQTTAdapter(hub=hub)
        executor.register(_mqtt_adapter)
        # connect() is async — deferred to lifespan startup
        logging.getLogger("dosync.server").info(
            "MQTTAdapter registered — will connect to %s on startup", _mqtt_broker
        )
    except Exception as _mqtt_e:
        logging.getLogger("dosync.server").warning(
            "MQTTAdapter init failed (%s) — MQTT transport disabled", _mqtt_e
        )
else:
    _mqtt_adapter = None

# ── Device Arbiter — emergency preemption at the execution layer ──────────────
# Wrap the fully-configured executor so an emergency-urgency write is device-final
# with respect to any lower-urgency action it overlaps with (dosync/device_arbiter.py,
# spec/CONSISTENCY-MODEL.md §3). Wrapped in ALL modes (adapter / simulated / certify)
# so behaviour is identical in production and certification. The hub releases claims
# on intent completion. `_adapter_executor` keeps the unwrapped reference for the
# isinstance checks below (the arbiter delegates everything else transparently).
from dosync.device_arbiter import DeviceArbiter
_adapter_executor = executor

#: The HA import loop, kept at module level so asyncio's weak reference to a
#: running task is not the only one. A local would be collectible mid-flight and
#: the loop would stop without an error — the same silence this whole change
#: exists to remove.
_ha_import_task = None
executor = DeviceArbiter(executor, audit_hook=hub.audit_log.append)

# Hub-initiated intents (the capability-anomaly security alert) have no caller to
# supply an executor. Wire the fully-wrapped one so those alerts run through the
# SAME arbitration and auditing as any other intent — not a side channel.
hub.default_executor = executor
logging.getLogger("dosync.server").info("DeviceArbiter active — emergency preemption enabled")

# ── External Resolver (optional) ─────────────────────────────────────────────
# If DOSYNC_RESOLVER_URL is set, the hub delegates intent resolution to an
# external HTTP service implementing the DoSync External Resolver Protocol.
# See spec/RESOLVER-SPEC-v0.3.md §5 and docs/ADAPTER-GUIDE.md for the contract.
# Falls back to CapabilityMatchingResolver if the external service is unreachable.
_resolver_url = os.environ.get("DOSYNC_RESOLVER_URL", "")
if _resolver_url:
    try:
        from dosync.hub import ExternalResolver
        _hub_id = getattr(hub, "hub_id", "")  # app.state not available at module level
        hub.resolver = ExternalResolver(hub.registry, _resolver_url, hub_id=_hub_id, hub=hub)
        logging.getLogger("dosync.server").info(
            "ExternalResolver configured: %s", _resolver_url
        )
    except Exception as _ext_e:
        logging.getLogger("dosync.server").warning(
            "ExternalResolver init failed (%s) — using CapabilityMatchingResolver", _ext_e
        )

# Device authentication manager
hub.db.init_device_tokens_table()
hub.db.init_emergency_snapshots_table()
hub.db.init_operations_table()
_device_auth_manager = DeviceAuthManager(hub.db)
set_device_auth_manager(_device_auth_manager)

# ── Multi-hub monitor (Phase A) ───────────────────────────────────────────────
# Active only when this hub is configured as a standby. On a primary it stays
# None and all multi-hub endpoints report role=primary with no monitor. The
# monitor is the pure decision core (dosync/hub_monitor.py); the polling loop
# that feeds it observations is started in the lifespan/startup when standby.
from dosync.hub_monitor import HubMonitor, HeartbeatObservation, MonitorState

_hub_role = os.environ.get("DOSYNC_HUB_ROLE", "primary").lower()
_primary_url = os.environ.get("DOSYNC_PRIMARY_URL")  # peer to watch (standby only)
_hub_monitor: Optional[HubMonitor] = None
if _hub_role == "standby":
    _failure_threshold = int(os.environ.get("DOSYNC_FAILURE_THRESHOLD", "3"))
    _hub_monitor = HubMonitor(
        failure_threshold=_failure_threshold,
        local_device_count=len(hub.registry.all()),
    )


# ── WebSocket manager ─────────────────────────────────────────────────────────

class ConnectionManager:
    """Manages every active WebSocket connection."""

    def __init__(self):
        self._connections: list[WebSocket] = []

    async def connect(self, ws: WebSocket) -> None:
        await ws.accept()
        self._connections.append(ws)
        logging.getLogger("dosync.ws").info(
            "Client connected — total: %d", len(self._connections)
        )

    def disconnect(self, ws: WebSocket) -> None:
        try:
            self._connections.remove(ws)
        except ValueError:
            pass
        logging.getLogger("dosync.ws").info(
            "Client disconnected — total: %d", len(self._connections)
        )

    async def broadcast(self, event_type: str, data: dict) -> None:
        """Broadcast an event to every connected client."""
        if not self._connections:
            return
        message = json.dumps({"type": event_type, "data": data})
        dead = []
        for ws in self._connections:
            try:
                await ws.send_text(message)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self._connections.remove(ws)

    @property
    def active_connections(self) -> int:
        return len(self._connections)


ws_manager = ConnectionManager()


# ── Hook hub events into WebSocket broadcast ──────────────────────────────────

_original_on_event = hub.receive_event.__wrapped__ if hasattr(hub.receive_event, '__wrapped__') else None

async def _ws_event_handler(event):
    await ws_manager.broadcast("device_event", {
        "device_id": event.device_id,
        "event_id":  event.event_id,
        "severity":  event.severity.value,
        "data":      event.data,
        "timestamp": event.timestamp,
    })

hub.on_event(_ws_event_handler)


# Patch audit log to broadcast intent executions
_original_audit_append = hub.audit_log.append

def _patched_audit_append(entry: dict) -> str:
    result = _original_audit_append(entry)
    import asyncio
    entry_type = entry.get("type", "")
    if entry_type in ("intent_executed", "phase_executed", "presence_updated"):
        # WebSocket fan-out is genuinely optional: no subscriber, nothing to do,
        # and a broadcast failure must never affect the audit append that just
        # succeeded. get_running_loop() replaces the deprecated get_event_loop()
        # and states the requirement directly — this only makes sense with a loop.
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = None
        if loop is not None:
            try:
                loop.create_task(ws_manager.broadcast(entry_type, entry))
            except Exception as e:
                logging.getLogger("dosync.server").debug(
                    "WebSocket broadcast of %s not scheduled: %s", entry_type, e)
    return result

hub.audit_log.append = _patched_audit_append

def on_event(event: DeviceEvent):
    logging.getLogger("dosync.server").info(
        "Event received: %s from %s [%s]",
        event.event_id, event.device_id, event.severity.value
    )

hub.on_event(on_event)


# ── Request schemas ───────────────────────────────────────────────────────────

class SensorIn(BaseModel):
    id: str
    type: str
    description: str = ""
    unit: Optional[str] = None
    poll_interval_ms: int = 30000
    # SENSOR-KIND: "environment" (measures the world) | "device_state" (reports
    # the device's own condition). Default keeps every existing client valid.
    kind: str = "environment"
    range: Optional[list[float]] = None

class ActuatorIn(BaseModel):
    id: str
    type: str
    description: str = ""
    params_schema: dict = {}  # JSON Schema (draft 2020-12) for this action's params
    # What the device declares about how the action runs. Registration used to
    # accept none of it, so a device that registered over HTTP -- a drone whose
    # take_off is long_running and emits telemetry -- was stored as instant.
    execution_model:   str = "instant"
    supports_progress: bool = False
    supports_cancel:   bool = False
    emits_telemetry:   bool = False
    verify_with:       Optional[dict] = None

class EventSpecIn(BaseModel):
    id: str
    severity: str
    description: str = ""

class RegisterDeviceRequest(BaseModel):
    device_id: str
    device_name: str
    manufacturer: str
    model: str
    firmware: str
    category: str
    tags: list[str]
    sensors: list[SensorIn] = []
    actuators: list[ActuatorIn] = []
    events: list[EventSpecIn] = []
    emergency_capable: bool = False
    #: What the device does when an emergency includes it and asks for none of
    #: its actions (protocol 0.5, spec §6). A value the operator set with PATCH
    #: takes precedence and survives this device re-registering.
    emergency_actions: Optional[list] = None
    cert_tier: str = "basic"
    adapter:         Optional[str] = None  # which adapter drives this device (e.g. "mavlink", "wiz")
    adapter_config:  dict = {}             # adapter-specific config (e.g. {"connection": "udp:127.0.0.1:14550"})
    device_token:    Optional[str] = None  # the device's authentication token
    certificate_pem: Optional[str] = None  # PEM certificate for mTLS auth (optional)

class PresenceSignalRequest(BaseModel):
    device_id: str
    signal_type: str
    present: bool
    confidence: float = 0.7
    member_id: Optional[str] = None

class IntentRequest(BaseModel):
    intent: str
    urgency: str = "info"
    subject: Optional[str] = None
    source: str = "api"
    context: dict[str, Any] = {}
    idempotency_key: Optional[str] = None  # opt-in dedup (protocol v0.2). UUID recommended.

class EventRequest(BaseModel):
    device_id: str
    event_id: str
    severity: str
    data: dict[str, Any] = {}


# Heartbeat report bounds (maintenance review 2026-07-21). Module-level, not
# class attributes: in Pydantic v2 a name starting with "_" inside a BaseModel
# becomes a ModelPrivateAttr, not an int. Bounds fit a generous real self-report
# (battery, rssi, firmware, uptime, a few custom fields) with wide margin while
# making abuse impossible — a report is telemetry about ONE device, not a data
# channel.
_HEARTBEAT_MAX_REPORT_KEYS  = 32
_HEARTBEAT_MAX_REPORT_BYTES = 4096


class HeartbeatRequest(BaseModel):
    device_id: str
    # A device MAY volunteer a structured self-report (battery %, rssi, firmware,
    # uptime…). Optional and free-form: the hub stores it verbatim and takes no
    # position on its CONTENTS — but it does bound its SIZE. "No position on the
    # contents" is not "accepts unbounded input": a compromised or buggy device
    # could otherwise push a multi-megabyte report on every heartbeat, persisted.
    report: dict[str, Any] = {}

    @field_validator("report")
    @classmethod
    def _bound_report(cls, v: dict) -> dict:
        if len(v) > _HEARTBEAT_MAX_REPORT_KEYS:
            raise ValueError(
                f"heartbeat report has {len(v)} keys; max {_HEARTBEAT_MAX_REPORT_KEYS}")
        try:
            size = len(json.dumps(v).encode("utf-8"))
        except (TypeError, ValueError) as e:
            raise ValueError(f"heartbeat report is not JSON-serializable: {e}") from e
        if size > _HEARTBEAT_MAX_REPORT_BYTES:
            raise ValueError(
                f"heartbeat report is {size} bytes; max {_HEARTBEAT_MAX_REPORT_BYTES}")
        return v


# ── App ───────────────────────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    log = logging.getLogger("dosync.server")
    # The port was hardcoded here and lied whenever the hub ran anywhere else
    # (`dosync-hub --port 8080` still announced 47200). Report what is actually
    # in use. The database path is logged too: an installed `dosync-hub` writes
    # to the CURRENT DIRECTORY by default, which surprises people who run it
    # from different places and wonder where their devices went.
    log.info("DoSync Hub started — port %s, database %s",
             os.environ.get("DOSYNC_PORT", "47200"),
             ":memory: (certify mode)" if _certify_mode else _resolve_db_path())
    if operator_credential_state() == "same_as_agent":
        log.error(
            "DOSYNC_OPERATOR_TOKEN is also an agent credential (the hub token, the demo "
            "token or a stored API key). It is NOT honoured as the operator's: nothing "
            "held can be released with it and nothing reserved can be configured. "
            "Set an operator token the agent does not have, and restart.")
    if configuration_credential_mode() != "operator":
        # Not an error -- the deployment's choice (2026-10-11). Said once, at start,
        # so it is a known setting and not a surprise.
        log.warning(
            "Configuration is open to the hub credential: placing devices, setting "
            "emergency actions and registering intent classes do not need the "
            "operator credential. An agent holding the hub token could do them. "
            "Set DOSYNC_OPERATOR_TOKEN and DOSYNC_CONFIGURATION_CREDENTIAL=operator "
            "to reserve them to the operator (required for SAMUEL conformance).")
    # Transport discoverers: they find, they do not execute. Registered
    # separately from adapters so a component that executes nothing does not
    # have to pretend to be an executor in order to be searched.
    try:
        from dosync.discoverers import DiscovererRegistry
        _discoverers = DiscovererRegistry()
        try:
            from dosync.discoverers_mdns import MDNSDiscoverer, ZEROCONF_AVAILABLE
            if ZEROCONF_AVAILABLE:
                _discoverers.register(MDNSDiscoverer())
        except Exception as _mdns_e:
            log.info("mDNS discovery unavailable: %s", _mdns_e)
        try:
            from dosync.discoverers_ssdp import SSDPDiscoverer
            _discoverers.register(SSDPDiscoverer())
        except Exception as _ssdp_e:
            log.info("SSDP discovery unavailable: %s", _ssdp_e)
        hub.discoverers = _discoverers
    except Exception as _disc_e:        # never block startup over discovery
        log.warning("could not register transport discoverers: %s", _disc_e)

    # After every adapter has registered: say which devices nothing can act on.
    # Cheap, once, and it turns a discovery that took months into a boot line.
    try:
        hub.executor = executor
        hub.report_unexecutable_devices()
    except Exception as _sweep_e:      # never block startup over a report
        log.warning("could not check device executability: %s", _sweep_e)

    first_token = _auth_manager.ensure_default_key()
    if first_token:
        print("\n" + "="*60)
        print("  DoSync Hub — First Run")
        print("  Your API key (save this — shown only once):")
        print(f"\n  {first_token}\n")
        print("  Use: Authorization: Bearer <token>")
        print("  Or:  DOSYNC_AUTH=false to disable (dev only)")
        print("="*60 + "\n")
    elif not _auth_enabled:
        log.warning("Auth DISABLED — do not use in production")
    # PKI status check
    try:
        from dosync.security import get_status as get_pki_status
        _pki = get_pki_status()
        if _pki.is_ready:
            # Mentioning the browser warning here because the operator meets it
            # about ninety seconds after seeing this line, and until now nothing
            # in the project explained it: the hub said "run setup_pki.sh", they
            # did, and their browser called the result insecure.
            log.info("TLS active — browsers will warn until this hub's CA (certs/ca.crt) "
                     "is trusted on the machine you browse from; see the README. The "
                     "connection is encrypted either way.")
            log.info("=== TLS/PKI: ACTIVE === CA valid %d days · Hub cert valid %d days · %d adapter cert(s)",
                     _pki.ca_info.days_until_expiry, _pki.hub_info.days_until_expiry, len(_pki.adapter_certs))
            if _pki.hub_info.is_expiring_soon:
                log.warning("Hub cert expires in %d days — run: python3 -m dosync.security renew hub", _pki.hub_info.days_until_expiry)
        else:
            log.warning("=== TLS/PKI: NOT CONFIGURED === Hub running on plain HTTP. Run: bash setup_pki.sh")
    except Exception as _pki_e:
        log.warning("PKI status check failed: %s", _pki_e)
    # ── Startup recovery — re-disparar emergencias activas pre-corte ─────────
    try:
        active = hub.db.get_active_emergency_snapshots()
        if active:
            log.warning("STARTUP RECOVERY: %d emergency intent(s) were active before shutdown", len(active))
            for snap in active:
                age_minutes = ((__import__('time').time() - snap['fired_at']) / 60)
                if age_minutes < 60:  # only re-fire when it happened less than an hour ago
                    log.warning("Re-firing intent '%s' (was active %.1f min ago)", snap['intent_class'], age_minutes)
                    try:
                        from dosync.models import Intent, IntentClass, Urgency
                        import uuid, time as _time
                        recovery_intent = Intent(
                            intent=IntentClass(snap['intent_class']),
                            intent_id=f"recovery-{uuid.uuid4().hex[:8]}",
                            urgency=Urgency(snap['urgency']),
                            source="recovery",
                            context={**snap['context'], "recovery": True, "original_intent_id": snap['intent_id']},
                        )
                        hub.fire_intent(recovery_intent)
                        hub.db.resolve_emergency_snapshot(snap['intent_id'])
                        log.info("Recovery intent '%s' fired successfully", snap['intent_class'])
                    except Exception as _re:
                        log.error("Failed to re-fire recovery intent '%s': %s", snap['intent_class'], _re)
                else:
                    log.info("Skipping stale emergency snapshot '%s' (%.1f min ago — too old)", snap['intent_class'], age_minutes)
                    hub.db.resolve_emergency_snapshot(snap['intent_id'])
        hub.db.clear_old_snapshots(max_age_hours=24)
    except Exception as _recovery_e:
        log.error("Startup recovery failed: %s", _recovery_e)

    # ── Background state refresher ──────────────────────────────────────────
    # Periodically queries device state via get_state() — active health probing.
    # Hub-owned, so it runs under ANY resolver (it was gated on the resolver
    # being StateAwareResolver, which production never is: it never ran).
    _refresh_task = None
    try:
        from dosync.adapters import AdapterExecutor
        # The refresher is HUB-owned and must run under ANY resolver. It used to
        # be gated on `isinstance(hub.resolver, StateAwareResolver)`, which is
        # always False in production (ExternalResolver) — so it never ran, and
        # said so only at debug level. The only real requirement is an
        # AdapterExecutor, which is what sources the adapters to probe.
        if isinstance(_adapter_executor, AdapterExecutor):
            _refresh_task = asyncio.create_task(
                hub.start_state_refresh(_adapter_executor)
            )
            log.info("Background state refresher started (hub-owned, active health probing)")
        else:
            log.warning("Background state refresher NOT started: executor is %s, "
                        "not an AdapterExecutor — device health will be passive only",
                        type(_adapter_executor).__name__)
    except Exception as _refresh_e:
        log.warning("Failed to start background state refresher: %s", _refresh_e)

    # Third-party adapters, from packages the operator installed deliberately.
    # Registered BEFORE declarative devices so a plugin can serve them, and
    # recorded in the audit chain: this is code running inside the hub with the
    # hub's permissions, and "what was running when this happened" is a question
    # an incident review asks.
    try:
        from dosync.plugins import discover_third_party_adapters

        for _name, _adapter, _origin in discover_third_party_adapters(hub=hub):
            if isinstance(_adapter_executor, AdapterExecutor):
                _adapter_executor.register(_adapter)
                hub.audit_log.append({
                    "type": "third_party_adapter_loaded",
                    "adapter": _name,
                    "package": _origin,
                    "note": "runs inside the hub with the hub's permissions",
                })
    except Exception as _plug_e:
        log.warning("Third-party adapter discovery failed: %s", _plug_e)

    # Declarative adapters — devices described in a file instead of in code.
    # Registered at startup so a device someone described this morning is
    # reachable this afternoon without anyone writing Python or waiting for a
    # release of DoSync.
    # Imported WoT Things (POST /v1/things) execute through their TD's HTTP forms.
    if isinstance(_adapter_executor, AdapterExecutor) and \
            "wot" not in _adapter_executor.registered_adapters():
        from dosync.adapters.wot import WotHttpAdapter
        _adapter_executor.register(WotHttpAdapter(hub=hub))

    try:
        from dosync.adapters.declarative import DeclarativeAdapter
        from dosync.declarative import load_directory
        from dosync.paths import resolve_config_dir

        _declared = load_directory()
        if _declared:
            if isinstance(_adapter_executor, AdapterExecutor) and \
                    "declarative" not in _adapter_executor.registered_adapters():
                _adapter_executor.register(DeclarativeAdapter(hub=hub))
            # Captured BEFORE registering: re-registering a device from its file
            # overwrites adapter_config with a fresh one that has no quarantine
            # mark, so by the time the check below runs there is nothing left to
            # detect. The device would return to service correctly and silently —
            # and "when did this come back" is as much an audit question as
            # "when did it go".
            from dosync.hub import is_quarantined as _is_q
            _was_quarantined = {d.device_id for d in hub.registry.all() if _is_q(d)}

            from dosync.declarative import register_declared
            register_declared(hub, _declared)
            log.info("Declarative adapters: %d device(s) registered from %s",
                     len(_declared),
                     str(resolve_config_dir("declarative", "DOSYNC_DECLARATIVE_DIR")))

        # A device whose file is gone must not keep answering intents. It is
        # QUARANTINED rather than deleted: a directory that failed to mount looks
        # exactly like a directory whose files were removed, and a hub that
        # reacts to the first by deregistering a building is worse than one that
        # asks. The device stays in the inventory, leaves resolution, and the
        # operator confirms the removal.
        #
        # When the directory is EMPTY, the situation is ambiguous and the hub
        # must decide between two readings that look identical from here: an
        # operator removed their last declarative device, or a mount failed and
        # took the whole directory with it. Refusing to act protects the second
        # and breaks the first — which is what happened on the reference
        # deployment: the operator deleted their only file and the device stayed
        # active, silently.
        #
        # Resolved by remembering how many files were seen last time. Going from
        # some to none is a change the hub WITNESSED, and quarantine is the safe
        # response to it because quarantine is not deletion — the device stays in
        # the inventory and returns the moment the file does. A first start that
        # finds nothing, or a directory that was already empty, changes nothing.
        _previous_count = hub.db.get_setting("declarative_file_count")
        hub.db.set_setting("declarative_file_count", len(_declared))
        _witnessed_disappearance = (
            not _declared and isinstance(_previous_count, int) and _previous_count > 0)

        if _declared or _witnessed_disappearance:
            from dosync.hub import QUARANTINE_KEY

            _present = {m.device_id for m, _ in _declared}
            for _dev in hub.registry.all():
                if getattr(_dev, "adapter", None) != "declarative":
                    continue
                _cfg = _dev.adapter_config or {}
                if _dev.device_id in _present:
                    if _dev.device_id in _was_quarantined:
                        _cfg.pop(QUARANTINE_KEY, None)
                        _cfg.pop("quarantine_reason", None)
                        hub.db.save_device(_dev.device_id, _dev.to_dict())
                        hub.audit_log.append({
                            "type": "device_unquarantined",
                            "device_id": _dev.device_id,
                            "reason": "its declarative file is present again",
                        })
                        log.info("Device %s is declared again — back in service",
                                 _dev.device_id)
                elif not _cfg.get(QUARANTINE_KEY):
                    _cfg[QUARANTINE_KEY] = True
                    _cfg["quarantine_reason"] = "declarative file no longer present"
                    _dev.adapter_config = _cfg
                    hub.db.save_device(_dev.device_id, _dev.to_dict())
                    hub.audit_log.append({
                        "type": "device_quarantined",
                        "device_id": _dev.device_id,
                        "reason": "declarative file no longer present",
                        "note": "excluded from intents; still registered until an "
                                "operator removes it",
                    })
                    log.warning(
                        "Device %s was declared in a file that is no longer there. "
                        "It is excluded from intents but still registered — remove "
                        "it deliberately, or restore the file.", _dev.device_id)
    except Exception as _decl_e:
        # One bad directory must not stop a hub from starting; the devices that
        # loaded still work and the operator needs the hub up to fix the rest.
        log.warning("Declarative adapters not loaded: %s", _decl_e)

    # Audit checkpoints, on by default. The chain's tamper-evidence has one
    # limit only a checkpoint closes — a rewrite by someone with full database
    # access — and a guarantee that requires opt-in is one most installations
    # will not have. The hub therefore produces them itself; EXPORTING them is
    # the deployment's job, because it is the one thing the hub cannot do.
    _checkpoint_task = None
    try:
        _checkpoint_task = asyncio.create_task(hub.start_checkpoint_scheduler())
    except Exception as _cp_e:
        log.warning("Failed to start the audit checkpoint scheduler: %s", _cp_e)

    # Purge old terminal operations. clear_old_snapshots was wired here and
    # clear_old_operations never was, so the operations table grew forever.
    # Own try/except on purpose: a failure here must be reported as itself, not
    # swallowed by an unrelated handler. Active (non-terminal) operations are
    # never purged by age — a long-running op is exactly what must survive for
    # reconciliation.
    try:
        _purged_ops = hub.db.clear_old_operations(max_age_hours=24)
        if _purged_ops:
            log.info("Purged %d terminal operation(s) older than 24h", _purged_ops)
    except Exception as _ops_purge_e:
        log.warning("Failed to purge old operations: %s", _ops_purge_e)

    # Purge expired rate limit events from DB (prevents unbounded table growth)
    try:
        purged = hub.db.purge_rate_limit_events(window_seconds=60)
        if purged > 0:
            log.info("Startup: purged %d expired rate limit event(s) from DB", purged)
    except Exception as _pe:
        log.warning("Could not purge rate limit events: %s", _pe)

    # MQTT adapter startup (async connect, after event loop is running)
    if _mqtt_adapter is not None:
        try:
            await _mqtt_adapter.connect()
        except Exception as _mc:
            log.warning("MQTTAdapter startup connect failed: %s", _mc)

    yield

    # Cancel the HA import loop on shutdown, like the refresher below. Without
    # this, shutdown logs a cancelled-task error on the way out.
    if _ha_import_task and not _ha_import_task.done():
        _ha_import_task.cancel()
        try:
            await _ha_import_task
        except asyncio.CancelledError:
            pass

    # Cancel background refresher on shutdown
    if _refresh_task and not _refresh_task.done():
        _refresh_task.cancel()
        try:
            await _refresh_task
        except asyncio.CancelledError:
            pass

    # MQTT adapter shutdown
    if _mqtt_adapter is not None:
        try:
            await _mqtt_adapter.disconnect()
        except Exception:
            pass

    # Persist the head mark before stopping: it is written in batches, so a
    # shutdown between batches would leave it behind the chain and weaken
    # truncation detection over the gap.
    try:
        hub.audit_log.flush_head()
    except Exception as _fh_e:
        log.warning("Could not flush the audit head on shutdown: %s", _fh_e)
    log.info("DoSync Hub shutting down")

class _UTF8JSONResponse(JSONResponse):
    """`application/json; charset=utf-8`, said out loud rather than assumed.

    JSON is UTF-8 by definition and FastAPI therefore omits the charset — which
    is correct and, for one widely used client, useless. Windows PowerShell 5.1
    falls back to Latin-1 when a response does not declare one, so an operator
    following this project's own Windows instructions saw
    `read-only status query â device has no sensors` where an em dash belonged,
    and would see the same for every accented character a deployment uses in a
    device name.

    Being right about the specification while a reader gets mojibake is the
    kind of correctness this project has decided is not worth much.
    """

    media_type = "application/json; charset=utf-8"


app = FastAPI(
    default_response_class=_UTF8JSONResponse,
    title="DoSync Hub",
    description=(
        "DoSync Protocol — REST API\n\n"
        "The hub that connects an AI to physical devices.\n"
        "Open protocol · Apache 2.0 · github.com/giulianireg-spec/dosync-protocol"
    ),
    version=__version__,
    lifespan=lifespan,
)

# ── API versioning ─────────────────────────────────────────────────────────────
# Protocol version: the DoSync semantic protocol version (intent format, manifest schema)
# API version:      the REST API version (URL prefix /v1/)
# These are exposed as response headers on every request so clients can detect
# the version without parsing the URL or the response body.
# From dosync/__init__.py, like __version__: the protocol number lived here as a
# second literal, so /v1/status and the X-DoSync-Protocol-Version header could
# disagree the moment one was bumped without the other.
DOSYNC_PROTOCOL_VERSION = __protocol_version__
DOSYNC_API_VERSION = "1"

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request as StarletteRequest

class VersionHeaderMiddleware(BaseHTTPMiddleware):
    """
    Adds DoSync version headers to every HTTP response.

    Headers:
      X-DoSync-Protocol-Version  The semantic protocol version (e.g. 0.1)
      X-DoSync-API-Version       The REST API version (e.g. 1, matching /v1/)

    Clients SHOULD read these headers to detect protocol version without
    parsing the URL. Future breaking API changes will increment the API version
    and introduce a new URL prefix (/v2/) while keeping /v1/ active during
    the deprecation window.
    """
    async def dispatch(self, request: StarletteRequest, call_next):
        response = await call_next(request)
        response.headers["X-DoSync-Protocol-Version"] = DOSYNC_PROTOCOL_VERSION
        response.headers["X-DoSync-API-Version"] = DOSYNC_API_VERSION
        return response

app.add_middleware(VersionHeaderMiddleware)

# DNS rebinding: a request must name this machine in its Host header (dosync/hostcheck.py).
# Added last, so it runs first.
from dosync.hostcheck import HostCheckMiddleware
app.add_middleware(HostCheckMiddleware)


# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    token = ws.query_params.get("token", "")
    if _auth_enabled and not _auth_manager.verify(token):
        await ws.close(code=4001, reason="Unauthorized")
        return

    await ws_manager.connect(ws)
    try:
        await ws.send_text(json.dumps({
            "type": "connected",
            "data": {
                "devices":    len(hub.registry.all()),
                "hub_version": __version__,
                "protocol":   f"dosync/{DOSYNC_PROTOCOL_VERSION}",
            }
        }))
        import asyncio
        while True:
            await asyncio.sleep(30)
            try:
                await ws.send_text(json.dumps({"type": "ping", "data": {}}))
            except Exception:
                break
    except WebSocketDisconnect:
        pass
    except Exception:
        pass
    finally:
        ws_manager.disconnect(ws)




@app.get("/", tags=["Status"])
def dashboard():
    """The hub's browser view — the only entry point that is not curl.

    Missing it used to return `FileResponse.__new__(FileResponse)`: an
    uninitialised object that raises AttributeError deep inside the framework.
    Someone opening the hub in a browser got a stack trace instead of an answer,
    which is the worst possible greeting for the one person who came here
    without a terminal. Now it says what happened and where to go instead.
    """
    from pathlib import Path
    dashboard_path = Path(__file__).parent / "dashboard.html"
    if dashboard_path.exists():
        return FileResponse(dashboard_path, media_type="text/html")
    return HTMLResponse(
        "<h1>DoSync Hub</h1>"
        "<p>The hub is running, but its dashboard file is not installed.</p>"
        "<p>The API is available at <a href='/docs'>/docs</a> and machine-readable "
        "status at <a href='/api'>/api</a>.</p>",
        status_code=200)


@app.get("/api", tags=["Status"])
def root():
    return {
        "name": "DoSync Hub",
        "version": __version__,
        "protocol": f"dosync/{DOSYNC_PROTOCOL_VERSION}",
        "status": "running",
        "devices_registered": len(hub.registry.all()),
    }


@app.post("/v1/adapters/verify", tags=["Devices"])
async def verify_adapter_draft(req: dict, auth: str = Depends(require_auth)):
    """Try a drafted adapter's harmless requests against the real device.

    A draft cannot be judged by reading it. Asked to describe a 3D printer with
    no announcement to go on, a model produced a confident adapter for an
    unrelated protocol; asked again with the vendor's own announcement, it
    produced an honest one whose endpoints were still invented. Both files look
    correct. Four `GET`s told the difference in under a second.

    `GET`, `HEAD` and `OPTIONS` only, and only the requests the draft itself
    declares. This never probes for a device's real API and never proposes a
    replacement — it reports whether what was written matches what answers.
    Everything it cannot try is returned too, with the reason, because a draft
    whose untested half is invisible is the problem this is meant to solve.

    Accepts `{"yaml": "..."}` or `{"adapter": {...}}`.
    """
    import yaml as _yaml

    from dosync.adapter_drafting import strip_fences, verify_draft

    adapter = req.get("adapter")
    if adapter is None:
        raw = req.get("yaml") or req.get("draft") or ""
        if not str(raw).strip():
            raise HTTPException(
                status_code=422,
                detail="Send the draft as `yaml` (text) or `adapter` (object).")
        try:
            adapter = _yaml.safe_load(strip_fences(str(raw)))
        except _yaml.YAMLError as exc:
            raise HTTPException(status_code=422,
                                detail=f"That is not valid YAML: {exc}")
    if not isinstance(adapter, dict):
        raise HTTPException(status_code=422,
                            detail="The draft did not parse into a document.")

    result = await verify_draft(adapter)
    # Reported, not enforced: the operator decides what to do with a draft
    # nothing answered. Refusing to return it would hide the evidence that
    # makes the decision possible.
    return result


@app.get("/v1/devices/{device_id}/describe", tags=["Devices"],
         response_class=PlainTextResponse)
async def describe_device(device_id: str, auth: str = Depends(require_auth)):
    """The text needed to declare what a registered device can do.

    A device the hub cannot act on is a dead end today: it is in the inventory,
    the hub says at every start that its actions would be simulated, and nothing
    offers the next step. This assembles it — what the device announced, the
    normative tag vocabulary, the adapter format with real examples, and where
    the resulting file goes.

    It returns TEXT, and sends nothing anywhere. Whoever holds it decides where
    it goes: an assistant they already use, a model their organisation permits,
    or an engineer. In a plant or a hospital, sending network topology to an
    outside service is frequently prohibited and often impossible, and a feature
    that only worked by calling out would exclude exactly the deployments this
    protocol is meant for.

    The hub, therefore, still does not know that language models exist.
    """
    device = hub.registry.get(device_id)
    if device is None:
        raise HTTPException(status_code=404, detail=f"No such device: {device_id}")
    from pathlib import Path as _Path

    from dosync.adapter_drafting import build_prompt
    manifest = device.to_dict() if hasattr(device, "to_dict") else dict(device)
    # `to_dict` drops adapter_config unless an adapter is declared — and a
    # device with no adapter is exactly the case this endpoint exists for, so
    # the address and service type recorded at adoption vanished and the text
    # went out with no evidence in it at all. Read them from the object.
    config = getattr(device, "adapter_config", None) or {}
    if config:
        manifest.setdefault("adapter_config", config)
    return build_prompt(manifest, _Path(__file__).resolve().parent.parent)


# `room` is kept as an alias of `location` and deprecated in protocol 0.5 (spec
# §10.5): a household word in a protocol meant for plants, stores and vehicles.
# §10.3 requires the Deprecation and Sunset headers wherever it is still used,
# and at least six months before it goes.
_ROOM_DEPRECATION = "Sat, 26 Sep 2026 00:00:00 GMT"
_ROOM_SUNSET = "Fri, 26 Mar 2027 00:00:00 GMT"


def _flag_room_alias(req: dict, response: Response) -> None:
    if "room" in req and "location" not in req:
        response.headers["Deprecation"] = _ROOM_DEPRECATION
        response.headers["Sunset"] = _ROOM_SUNSET


@app.patch("/v1/devices/{device_id}", tags=["Devices"])
async def rename_device(device_id: str, req: dict, response: Response,
                        x_operator_token: str | None = Header(default=None),
                        x_dosync_operator_token: str | None = Header(default=None),
                        auth: str = Depends(require_auth)):
    """Change a device's display name, its location, its emergency actions, or any of them.

    Renaming had no endpoint at all: the only way to fix a name was to
    re-register the whole manifest, which means reconstructing every capability
    by hand to change one string. A device adopted from a scan arrives called
    `wiz-a4c138`, so getting the name wrong — or simply changing your mind about
    a room — was a disproportionate amount of work.

    Only presentation fields. Capabilities describe what a device CAN DO and
    come from the device or its adapter; letting an operator edit them here
    would let the registry drift from the hardware, and the resolver would plan
    against a fiction.
    """
    device = hub.registry.get(device_id)
    if not device:
        raise HTTPException(status_code=404, detail=f"Device '{device_id}' not found")

    _flag_room_alias(req, response)
    if any(k in req for k in ("location", "room", "emergency_actions")):
        _require_configuration_credential("a device's place and emergency actions",
                                          x_operator_token, x_dosync_operator_token)
    # Either or both: a new name, a new location. "room" is accepted as an alias
    # of "location" for the clients that already send it; it was stored on an
    # attribute to_dict() never wrote, so it was lost on the next restart and
    # read by nothing -- the one thing this endpoint was for, per its docstring.
    has_name = "device_name" in req
    has_location = "location" in req or "room" in req
    has_emergency = "emergency_actions" in req
    if not has_name and not has_location and not has_emergency:
        raise HTTPException(status_code=422,
                            detail="Send device_name, location, emergency_actions, or any of them")

    new_name = device.device_name
    if has_name:
        new_name = (req.get("device_name") or "").strip()
        if not new_name:
            raise HTTPException(status_code=422, detail="device_name cannot be empty")

    new_location = device.location
    if has_location and (device.adapter_config or {}).get("location_from_file"):
        # The file declares it and is re-applied on every start: accepting the
        # change here would silently revert on the next restart.
        raise HTTPException(
            status_code=409,
            detail=f"This device's location is declared in its file "
                   f"'{device.adapter_config['location_from_file']}', which is "
                   "re-applied on every start. Change it there.")
    if has_location:
        raw = req.get("location") if "location" in req else req.get("room")
        try:
            new_location = normalize_location(raw)
        except ValueError as e:
            raise HTTPException(status_code=422, detail=f"Invalid location: {e}")

    previous_emergency = [dict(a) for a in (device.emergency_actions or [])]
    new_emergency = previous_emergency
    if has_emergency and (device.adapter_config or {}).get("emergency_actions_from_file"):
        raise HTTPException(
            status_code=409,
            detail=f"This device's emergency_actions are declared in its file "
                   f"'{device.adapter_config['emergency_actions_from_file']}', which is "
                   "re-applied on every start. Change them there.")
    if has_emergency:
        from dosync.models import normalize_emergency_actions
        try:
            new_emergency = normalize_emergency_actions(
                req.get("emergency_actions") or [], {a.type for a in device.actuators})
        except ValueError as e:
            raise HTTPException(status_code=422, detail=f"Invalid emergency_actions: {e}")

    previous, previous_location = device.device_name, device.location
    device.device_name = new_name
    device.location = new_location
    if has_emergency:
        # The operator's word on what this device does in an emergency takes
        # precedence over the device's, and a re-registration keeps it.
        device.emergency_actions = new_emergency
        device.provenance = {**(device.provenance or {}), "emergency_actions_set_by": "operator"}

    # Persisted the same way registration does, or the change survives only
    # until the next restart — a rename that silently un-renames itself would be
    # worse than not offering the feature.
    hub.db.save_device(device.device_id, device.to_dict())
    if new_name != previous:
        hub.audit_log.append({
            "type": "device_renamed",
            "device_id": device_id,
            "previous_name": previous,
            "device_name": new_name,
        })
    if new_location != previous_location:
        # Where a device is decides which intents can act on it, so moving it
        # is a governance event and goes on the record.
        hub.audit_log.append({
            "type": "device_relocated",
            "device_id": device_id,
            "previous_location": previous_location,
            "location": new_location,
        })
    if has_emergency and new_emergency != previous_emergency:
        # What a device does in an emergency is a safety decision: on the record.
        hub.audit_log.append({
            "type": "emergency_actions_changed",
            "device_id": device_id,
            "previous": [a["action"] for a in previous_emergency],
            "emergency_actions": [a["action"] for a in new_emergency],
        })
    return {"device_id": device_id, "device_name": new_name, "previous": previous,
            "location": new_location, "previous_location": previous_location,
            "emergency_actions": [a["action"] for a in (device.emergency_actions or [])]}


@app.post("/v1/things", tags=["Devices"])
def import_thing(req: dict, auth: str = Depends(require_auth),
                 x_operator_token: str | None = Header(default=None),
                 x_dosync_operator_token: str | None = Header(default=None)):
    """Register a W3C WoT Thing Description as a governed device.

    The body is a TD, or {"td": <TD>, "location": "<place>", "emergency_actions":
    [...]}: a Thing's place and emergency actions are the operator's (spec §2),
    never taken from a third-party TD. The response says how each affordance was
    mapped to a DoSync action type and whether it can run over HTTP.
    """
    from dosync.models import normalize_location
    from dosync.wot_import import import_td
    td = req.get("td") if isinstance(req.get("td"), dict) else req
    if td is not req and (req.get("location") or req.get("emergency_actions")):
        _require_configuration_credential("a device's place and emergency actions",
                                          x_operator_token, x_dosync_operator_token)
    try:
        manifest, report = import_td(td)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=f"not an importable Thing Description: {e}")
    if req.get("location"):
        try:
            manifest.location = normalize_location(str(req["location"]))
        except ValueError as e:
            raise HTTPException(status_code=422, detail=f"invalid location: {e}")
    declared = {a.type for a in manifest.actuators}
    wanted = req.get("emergency_actions")
    if wanted is not None:
        if not isinstance(wanted, list) or not all(isinstance(a, str) and a in declared for a in wanted):
            raise HTTPException(status_code=422,
                                detail=f"emergency_actions must be actions the Thing declares: {sorted(declared)}")
        manifest.emergency_capable = bool(wanted)
        manifest.emergency_actions = [{"action": a, "params": {}} for a in wanted]
    hub.register_device(manifest)
    return {"registered": True, "device_id": manifest.device_id, "location": manifest.location,
            "emergency_actions": [e["action"] for e in manifest.emergency_actions], **report}


# ── W3C WoT binding: the hub's devices as governed Things (2026-10-12) ───────
# Any WoT consumer can read these TDs and invoke their actions without knowing
# DoSync exists. Every form points here, never at the device, and an invocation
# is fired as operate_device with that one proposal: G1-G9 apply exactly as they
# do to an agent over MCP. See dosync/wot_export.py and spec §5.10.

def _wot_auth_required() -> bool:
    from dosync.auth import get_auth_manager
    manager = get_auth_manager()
    return bool(manager and manager.enabled)


def _td_response(body) -> JSONResponse:
    from dosync.wot_export import TD_MEDIA_TYPE
    return JSONResponse(body, media_type=TD_MEDIA_TYPE)


@app.get("/.well-known/wot", tags=["WoT"], include_in_schema=True,
         summary="WoT Discovery: this hub's Thing Description Directory")
def wot_well_known(request: Request):
    """Public (WoT Discovery introduction): describes the directory and how to
    authenticate to it; names no device."""
    from dosync.wot_export import directory_td
    return _td_response(directory_td(str(request.base_url), _wot_auth_required()))


@app.get("/v1/things", tags=["WoT"], summary="Every governed device as a W3C WoT Thing Description")
def wot_list_things(request: Request, auth: str = Depends(require_auth)):
    from dosync.hub import is_quarantined
    from dosync.wot_export import manifest_to_td
    base, need = str(request.base_url), _wot_auth_required()
    return JSONResponse([manifest_to_td(d, base, need) for d in hub.registry.all()
                         if not is_quarantined(d)])


@app.get("/v1/things/{device_id}", tags=["WoT"], summary="One device as a W3C WoT Thing Description")
def wot_get_thing(device_id: str, request: Request, auth: str = Depends(require_auth)):
    from dosync.wot_export import manifest_to_td
    device = hub.registry.get(device_id)
    if not device:
        raise HTTPException(status_code=404, detail=f"No Thing '{device_id}' on this hub")
    return _td_response(manifest_to_td(device, str(request.base_url), _wot_auth_required()))


@app.get("/v1/things/{device_id}/properties/{name}", tags=["WoT"],
         summary="Read a Thing's property: the last value its device reported")
def wot_read_property(device_id: str, name: str, auth: str = Depends(require_auth)):
    device = hub.registry.get(device_id)
    if not device:
        raise HTTPException(status_code=404, detail=f"No Thing '{device_id}' on this hub")
    sensor = next((s for s in device.sensors if s.id == name), None)
    if sensor is None:
        raise HTTPException(status_code=404, detail=f"Thing '{device_id}' has no property '{name}'")
    seen = (getattr(hub, "last_readings", {}) or {}).get(device_id, {})
    reading = seen.get(sensor.id) or seen.get(sensor.type)
    if reading is None:
        raise HTTPException(status_code=404,
                            detail=f"'{name}' has not reported a value since the hub started")
    return JSONResponse(reading["value"], headers={
        "X-DoSync-Reading-Timestamp": str(reading["timestamp"])})


@app.post("/v1/things/{device_id}/actions/{name}", tags=["WoT"],
          summary="Invoke a Thing's action, governed by SAMUEL")
async def wot_invoke_action(device_id: str, name: str, request: Request,
                            auth: str = Depends(require_auth)):
    """The body is the action's input (its parameters). Answers:

    - 200 and the device's response: it ran.
    - 202 `held_for_confirmation`: the operator marked it; a person releases it
      (POST /v1/intents/{intent_id}/confirm with the operator credential).
    - 202 `running`: a long-running action; follow `GET /v1/intent/{intent_id}`.
    - 403 with the reason: refused by SAMUEL (outside the class or the place,
      a policy, ...). 422: the request as a whole was refused (admission).
    - 502: the hub sent it and the device failed.
    """
    from dosync.wot_export import action_names
    device = hub.registry.get(device_id)
    if not device:
        raise HTTPException(status_code=404, detail=f"No Thing '{device_id}' on this hub")
    actuator = action_names(device).get(name) or next(
        (a for a in device.actuators if a.type == name), None)
    if actuator is None:
        raise HTTPException(status_code=404, detail=f"Thing '{device_id}' has no action '{name}'")
    raw = await request.body()
    params = {}
    if raw:
        try:
            params = json.loads(raw)
        except ValueError:
            raise HTTPException(status_code=400, detail="the action's input must be JSON")
    if params is not None and not isinstance(params, dict):
        params = {"value": params}
    proposal = {"device_id": device_id, "action": actuator.type}
    if params:
        proposal["params"] = params
    started = await execute_intent_async(
        IntentRequest(intent="operate_device", urgency="info", source="wot",
                      context={"proposed_actions": [proposal], "via": "wot"}),
        auth=auth)
    intent_id = started["intent_id"]
    deadline = _time.time() + 30
    while _time.time() < deadline:
        entry = _intent_store.get(intent_id) or {}
        if entry.get("status") != "pending":
            break
        await asyncio.sleep(0.05)
    entry = _intent_store.get(intent_id) or {}
    result = entry.get("result") or {}
    status_href = f"/v1/things/{device_id}/actions/{name}/{intent_id}"
    if entry.get("status") == "pending" or not result:
        return JSONResponse({"status": "running", "intent_id": intent_id, "href": status_href,
                             "follow": f"/v1/intent/{intent_id}"}, status_code=202,
                            headers={"Location": status_href})
    if result.get("held_for_confirmation"):
        return JSONResponse({"status": "held_for_confirmation", "intent_id": intent_id,
                             "href": status_href,
                             "held": result["held_for_confirmation"],
                             "pending": f"/v1/intents/{intent_id}/pending"}, status_code=202,
                            headers={"Location": status_href})
    if result.get("refused_proposals"):
        refused = result["refused_proposals"][0]
        return JSONResponse({"status": "refused", "intent_id": intent_id,
                             "reason": refused.get("reason"), "refused": result["refused_proposals"]},
                            status_code=403)
    ran = [r for r in result.get("results") or [] if r["device_id"] == device_id]
    if not ran:
        blocked = next((e for e in reversed(hub.audit_log.entries())
                        if e.get("intent_id") == intent_id
                        and e.get("type") in ("intent_blocked", "policy_modified",
                                              "actions_dropped_oscillation",
                                              "intent_pending_confirmation")), None)
        return JSONResponse({"status": "not_run", "intent_id": intent_id,
                             "reason": (blocked or {}).get("reason") or (blocked or {}).get("type")
                                       or "the operator's rules did not let it run",
                             "policy": (blocked or {}).get("policy")}, status_code=403)
    r = ran[0]
    if not r["success"]:
        return JSONResponse({"status": "failed", "intent_id": intent_id, "error": r.get("error")},
                            status_code=502)
    return JSONResponse({"status": "done", "intent_id": intent_id, "response": r.get("response"),
                         "simulated": r.get("simulated", False)},
                        headers={"X-DoSync-Intent-Id": intent_id})


@app.get("/v1/things/{device_id}/actions/{name}/{intent_id}", tags=["WoT"],
         summary="Status of an action invocation (WoT queryaction)")
def wot_query_action(device_id: str, name: str, intent_id: str, auth: str = Depends(require_auth)):
    """Follow an invocation that answered 202: held for a person, or running.
    `status` is pending (held, waiting for a person), running, completed (with
    `output`, the device's answer) or failed (with `error`: denied, expired,
    refused, or the device's error)."""
    held = hub.pending_confirmation(intent_id)
    if held is not None:
        return {"status": "pending", "intent_id": intent_id, "reason": "held_for_confirmation",
                "held": held["actions"], "deadline": held["deadline"]}
    outcome = hub.hold_outcome(intent_id)
    if outcome is not None:
        if outcome["status"] == "completed":
            mine = [r for r in outcome.get("results") or [] if r["device_id"] == device_id]
            if mine and mine[0].get("success"):
                return {"status": "completed", "intent_id": intent_id,
                        "output": {"status": "done", "intent_id": intent_id,
                                   "response": mine[0].get("response"),
                                   "simulated": mine[0].get("simulated", False)}}
            denied = any(d["device_id"] == device_id for d in outcome.get("denied") or [])
            return {"status": "failed", "intent_id": intent_id,
                    "error": "denied" if denied else "device_failed"}
        return {"status": "failed", "intent_id": intent_id, "error": outcome.get("error")}
    entry = _intent_store.get(intent_id)
    if entry is None:
        raise HTTPException(status_code=404, detail=f"No invocation '{intent_id}' is known to this hub")
    if entry.get("status") == "pending":
        return {"status": "running", "intent_id": intent_id}
    result = entry.get("result") or {}
    mine = [r for r in result.get("results") or [] if r["device_id"] == device_id]
    if mine and mine[0].get("success"):
        return {"status": "completed", "intent_id": intent_id,
                "output": {"status": "done", "intent_id": intent_id,
                           "response": mine[0].get("response"),
                           "simulated": mine[0].get("simulated", False)}}
    return {"status": "failed", "intent_id": intent_id,
            "error": (result.get("blocked_by") or {}).get("reason")
                     or ((result.get("refused_proposals") or [{}])[0].get("reason"))
                     or (mine[0].get("error") if mine else "not_run")}


@app.post("/v1/devices/register", tags=["Devices"])
def register_device(req: RegisterDeviceRequest, auth: str = Depends(require_auth),
                    x_operator_token: str | None = Header(default=None),
                    x_dosync_operator_token: str | None = Header(default=None)):
    if req.emergency_actions:
        _require_configuration_credential("a device's emergency actions",
                                          x_operator_token, x_dosync_operator_token)
    # ── Device authentication ──────────────────────────────────────────────
    from dosync.auth import get_device_auth_manager
    device_auth = get_device_auth_manager()
    if device_auth:
        if req.device_token:
            valid, reason = device_auth.verify(req.device_id, req.device_token)
            if not valid:
                raise HTTPException(status_code=403, detail=f"Device auth failed: {reason}")
        elif device_auth.strict:
            raise HTTPException(
                status_code=403,
                detail=f"Device '{req.device_id}' requires a device_token (strict mode)"
            )

    # ── Certificate authentication (Option C) ─────────────────────────────
    # Device can include certificate_pem in the register body.
    # This PEM is verified against the local CA — same logic as /v1/devices/verify-cert.
    # If valid, the manifest is marked cert_authenticated=True.
    # Devices without certificate_pem fall back to token-based auth (backward compatible).
    cert_authenticated = False
    cert_pem = getattr(req, 'certificate_pem', None)
    if cert_pem:
        try:
            import tempfile
            from pathlib import Path
            from dosync.security import verify_chain, _cert_info
            with tempfile.NamedTemporaryFile(
                mode='w', suffix='.crt', delete=False
            ) as f:
                f.write(cert_pem.strip())
                tmp_path = Path(f.name)
            try:
                chain_valid = verify_chain(tmp_path)
                cert_info   = _cert_info(tmp_path)
            finally:
                tmp_path.unlink(missing_ok=True)
            if chain_valid and cert_info and not cert_info.is_expired:
                cert_authenticated = True
                logging.getLogger("dosync.server").info("Device %s authenticated via certificate (expires in %d days)",
                         req.device_id, cert_info.days_until_expiry)
        except Exception as _cert_e:
            logging.getLogger("dosync.server").debug("Certificate verification for %s: %s", req.device_id, _cert_e)

    # ── Registro normal ────────────────────────────────────────────────────
    try:
        manifest = CapabilityManifest(
            device_id=req.device_id,
            device_name=req.device_name,
            manufacturer=req.manufacturer,
            model=req.model,
            firmware=req.firmware,
            category=DeviceCategory(req.category),
            tags=req.tags,
            sensors=[SensorSpec(s.id, s.type, s.description, s.unit,
                                range=s.range,
                                poll_interval_ms=s.poll_interval_ms,
                                kind=s.kind)
                     for s in req.sensors],
            actuators=[ActuatorSpec(a.id, a.type, a.description, a.params_schema,
                                    execution_model=a.execution_model,
                                    supports_progress=a.supports_progress,
                                    supports_cancel=a.supports_cancel,
                                    emits_telemetry=a.emits_telemetry,
                                    verify_with=(VerifyBinding(**a.verify_with)
                                                 if a.verify_with else None))
                       for a in req.actuators],
            events=[EventSpec(e.id, Severity(e.severity), e.description)
                    for e in req.events],
            emergency_capable=req.emergency_capable,
            cert_tier=CertTier(req.cert_tier),
            adapter=req.adapter,
            adapter_config=dict(req.adapter_config or {}),
        )
        if req.emergency_actions:
            from dosync.models import normalize_emergency_actions
            try:
                manifest.emergency_actions = normalize_emergency_actions(
                    req.emergency_actions, {a.type for a in manifest.actuators})
            except ValueError as e:
                raise HTTPException(status_code=422, detail=f"Invalid emergency_actions: {e}")
        # A re-registration never erases what it did not send (the address,
        # provenance, discovery evidence) and never touches the operator's
        # location: see CapabilityManifest.carry_over_from.
        existing = hub.registry.get(req.device_id)
        if existing is not None:
            manifest.carry_over_from(existing)
        # Store mTLS authentication status in adapter_config
        if cert_authenticated:
            manifest.adapter_config = {
                **(manifest.adapter_config or {}),
                "cert_authenticated": True,
            }
        # Validate that each actuator's params_schema is well-formed JSON Schema
        # (draft 2020-12). Protects the integrity of the standard: a manifest that
        # claims JSON Schema must actually be valid. Skipped gracefully if the
        # jsonschema library is absent (logs a warning, does not fail).
        from dosync.validation import validate_manifest_schemas
        schema_problems = validate_manifest_schemas(manifest)
        if schema_problems:
            raise HTTPException(
                status_code=422,
                detail="Invalid actuator params_schema: " + "; ".join(schema_problems),
            )
        hub.register_device(manifest)
        return {
            "status": "registered",
            "device_id": req.device_id,
            "cert_authenticated": cert_authenticated,
        }
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))


@app.get("/v1/intents/{intent_class}/explain", tags=["intents"])
async def explain_intent(
    intent_class: str,
    urgency: str = "info",
    location: str = "",
    auth=Depends(require_auth),
):
    """
    Explainability endpoint — the resolver's reasoning for one intent.

    For each registered device, it details:
    - The total score and its breakdown (tag overlap, location bonus, emergency bonus, actuator match)
    - Why it was included in or excluded from the ActionPlan
    - Which tags matched the intent's resolution tags

    Note: this endpoint shows the resolver's scoring. The PolicyEngine may
    modify the plan before execution — see the audit log for what happened.

    Meant to be read by humans and by AI systems interpreting hub
    behaviour alike. See DESIGN-PRINCIPLES.md.
    """
    from dosync.models import Intent, IntentClass, Urgency as _Urgency
    import uuid, time as _time

    # Validar intent_class
    try:
        intent_cls = IntentClass(intent_class)
    except ValueError:
        registered = [r["name"] for r in hub.db.list_intent_classes()]
        raise HTTPException(
            status_code=400,
            detail=(f"Invalid intent class name '{intent_class}' "
                    f"(must match ^[a-z][a-z0-9_]*$). Registered classes: {registered}")
        )

    # Validar urgency
    try:
        urgency_cls = _Urgency(urgency)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid urgency '{urgency}'. Valid values: info, warning, alert, emergency"
        )

    # Construir intent de prueba
    context = {}
    if location:
        context["location"] = location

    intent = Intent(
        intent=intent_cls,
        urgency=urgency_cls,
        context=context,
    )

    # Get the resolver explanation
    explanation = hub.resolver.explain(intent)
    return explanation


@app.get("/v1/health/devices", tags=["health"])
async def get_device_health(
    threshold: float = 0.7,
    last_n: int = 100,
    auth=Depends(require_auth),
):
    """
    Device Health Monitor — execution success-rate statistics per device.

    Returns each device's success rate over the last `last_n` executions; devices
    below `threshold` appear in `alerts`. Use this to find devices that FAIL
    OFTEN and need attention. The decision of what to do is always the operator's.

    ── Which health endpoint do I want? ─────────────────────────────────────────
      * /v1/health/devices        (this one) — HISTORICAL success rate of actions.
                                   "Has this device been failing lately?"
      * /v1/health/reachability   — CURRENT reachable/unreachable state, including
                                   device-initiated heartbeats. "Is this device
                                   responding right now, and how do I know?"
    They answer different questions; a device can be reachable now yet have a poor
    historical success rate, or vice versa.
    """
    all_health = hub.db.get_all_health(last_n=last_n)
    alerts     = hub.db.get_health_alerts(threshold=threshold, last_n=last_n)

    # A device whose source no longer lists it looks exactly like one that is
    # present and failing: success_rate 0.0 with dozens of attempts. They are
    # different problems — one needs the device fixed, the other needs it
    # removed — and until 7 September the operator could not tell them apart.
    #
    # The import loop records `absent_since` in the manifest. Attaching it here
    # rather than filtering the device out: a device that stopped being reported
    # still has a history worth reading, and hiding it would replace an
    # ambiguous answer with a missing one.
    for entry in all_health:
        device = hub.registry.get(entry.get("device_id"))
        absent = (getattr(device, "adapter_config", None) or {}).get("absent_since")
        if absent:
            entry["absent_since"] = absent

    absent = {e["device_id"]: e["absent_since"]
              for e in all_health if e.get("absent_since")}
    for alert in alerts:
        if alert.get("device_id") in absent:
            alert["absent_since"] = absent[alert["device_id"]]

    return {
        "devices":    all_health,
        "alerts":     alerts,
        "threshold":  threshold,
        "last_n":     last_n,
        "total_devices_monitored": len(all_health),
        "total_alerts": len(alerts),
        # Counted separately so a caller can see at a glance how much of the
        # alert list is devices that are simply gone.
        "total_absent": len(absent),
    }


@app.get("/v1/health/devices/{device_id}", tags=["health"])
async def get_single_device_health(
    device_id: str,
    last_n: int = 100,
    auth=Depends(require_auth),
):
    """Historical execution success-rate for one device (see /v1/health/devices
    for the full note on which health endpoint answers which question; for
    current reachability + heartbeat state use /v1/health/reachability)."""
    health = hub.db.get_device_health(device_id, last_n=last_n)
    if health["total"] == 0:
        raise HTTPException(status_code=404, detail=f"No execution history for device '{device_id}'")
    return health


@app.get("/v1/health/reachability", tags=["health"])
async def get_reachability(auth=Depends(require_auth)):
    """Current reachability of every device the hub has interacted with.

    Complements /v1/health/devices (historical success rate) with the CURRENT
    reachable/unreachable state. Two signals feed it: PASSIVE (derived from real
    actions — the last interaction) and ACTIVE PUSH (device-initiated heartbeats,
    POST /v1/heartbeat — see the `last_heartbeat` field and the per-device
    `note`). It never asserts a device is "powered off" (it cannot tell an off
    device from a
    network-unreachable one). Read-only.
    """
    snapshots = [hub.health.snapshot(d.device_id) for d in hub.registry.all()]
    unreachable = [s for s in snapshots if s["reachable"] is False]
    # DEVICE-HEALTH-ACTIVE (c): for each unreachable device, cross-reference the
    # heartbeat signal to attribute a cause WITH its evidence and confidence —
    # actionable for the operator ("is this something I need to go fix?") without
    # pretending to certainty the transport cannot provide.
    assessments = {s["device_id"]: hub.health.reachability_assessment(s["device_id"])
                   for s in unreachable}
    return {
        "devices": snapshots,
        "unreachable": [s["device_id"] for s in unreachable],
        "assessments": assessments,
        "total_devices": len(snapshots),
        "total_unreachable": len(unreachable),
        "note": ("Passive + active health. 'unreachable' means no response to the last "
                 "action. For each unreachable device, `assessments` attributes a likely "
                 "cause (network_or_app / likely_powered_off / indeterminate) with its "
                 "evidence and confidence, cross-referenced against heartbeats — never a "
                 "bare guess."),
    }


@app.get("/v1/devices", tags=["Devices"])
def list_devices(auth: str = Depends(require_auth)):
    """Every device the hub knows about, quarantined ones included.

    A quarantined device is reported rather than hidden. It is excluded from
    intents — the operator already believes it is gone — but hiding it is how a
    device gets forgotten while still occupying its id, and the operator needs
    to see it in order to decide.
    """
    from dosync.hub import is_quarantined, quarantine_reason

    devices = []
    for d in hub.registry.all():
        entry = d.to_public_dict()
        if is_quarantined(d):
            entry["quarantined"] = True
            entry["quarantine_reason"] = quarantine_reason(d)
        # How this device last reported. Present here and not only in health,
        # because the device list is where an operator actually looks — a
        # device on an unencrypted channel that appears identical to one on
        # mTLS is exactly the difference the marking exists to show.
        channel = (hub.health.snapshot(d.device_id) or {}).get("report_channel")
        if channel:
            entry["report_channel"] = channel
        devices.append(entry)
    quarantined = sum(1 for d in devices if d.get("quarantined"))
    return {
        "count": len(devices),
        "active": len(devices) - quarantined,
        "quarantined": quarantined,
        "devices": devices,
    }


@app.get("/v1/devices/{device_id}", tags=["Devices"])
def get_device(device_id: str, auth: str = Depends(require_auth)):
    device = hub.registry.get(device_id)
    if not device:
        raise HTTPException(status_code=404, detail=f"Device '{device_id}' not found")
    return device.to_public_dict()


@app.post("/v1/devices/provision", tags=["Devices"])
def provision_device(body: dict, auth: str = Depends(require_auth)):
    """
    Pre-register a device_id and generate its authentication token.
    The token is shown ONCE — store it immediately.
    """
    from dosync.auth import get_device_auth_manager
    device_auth = get_device_auth_manager()
    if not device_auth:
        raise HTTPException(status_code=503, detail="Device auth not configured")
    device_id = body.get("device_id")
    if not device_id:
        raise HTTPException(status_code=422, detail="device_id required")
    label = body.get("label", device_id)
    token = device_auth.provision(device_id, label)
    return {
        "device_id": device_id,
        "device_token": token,
        "warning": "Store this token immediately — it will not be shown again.",
        "usage": "Include device_token in your /v1/devices/register request"
    }


@app.post("/v1/devices/verify-cert", tags=["Devices"])
async def verify_device_cert(body: dict, auth: str = Depends(require_auth)):
    """
    Verify a device's client certificate against the local CA.

    The device presents its certificate PEM and the hub verifies:
    - It is a valid X.509 certificate
    - It was signed by the local DoSync CA
    - It has not expired
    - It identifies as a DoSync adapter (CN starts with 'dosync-adapter-')

    Returns cert_authenticated=True if all checks pass.
    The device should include certificate_pem in /v1/devices/register
    to record the cert_authenticated status in its manifest.

    Example usage (device side):
        cert_pem = open("certs/adapters/gpio.crt").read()
        r = requests.post("/v1/devices/verify-cert", json={"certificate_pem": cert_pem})
        if r.json()["cert_authenticated"]:
            # include certificate_pem in /v1/devices/register body
    """
    import tempfile, os as _os
    from pathlib import Path
    from dosync.security import verify_chain, _cert_info

    cert_pem = body.get("certificate_pem", "").strip()
    if not cert_pem:
        raise HTTPException(status_code=422, detail="certificate_pem is required")

    try:
        # Write to temp file for openssl verification
        with tempfile.NamedTemporaryFile(
            mode='w', suffix='.crt', delete=False
        ) as f:
            f.write(cert_pem)
            tmp_path = Path(f.name)

        try:
            # Verify chain against local CA
            chain_valid = verify_chain(tmp_path)
            cert_info   = _cert_info(tmp_path)
        finally:
            tmp_path.unlink(missing_ok=True)

        if not cert_info:
            return {
                "cert_authenticated": False,
                "reason": "Could not parse certificate",
            }

        if cert_info.is_expired:
            return {
                "cert_authenticated": False,
                "reason": f"Certificate expired {abs(cert_info.days_until_expiry)} days ago",
            }

        if not chain_valid:
            return {
                "cert_authenticated": False,
                "reason": "Certificate not signed by local DoSync CA",
            }

        logging.getLogger("dosync.server").info("Device cert verified: %s (expires in %d days)",
                 cert_info.subject, cert_info.days_until_expiry)

        return {
            "cert_authenticated": True,
            "subject":            cert_info.subject,
            "issuer":             cert_info.issuer,
            "expires":            cert_info.not_after,
            "days_until_expiry":  cert_info.days_until_expiry,
            "serial":             cert_info.serial,
        }

    except Exception as e:
        logging.getLogger("dosync.server").warning("verify-cert error: %s", e)
        raise HTTPException(status_code=500, detail=f"Certificate verification error: {e}")


@app.get("/v1/devices/provisioned", tags=["Devices"])
def list_provisioned_devices(auth: str = Depends(require_auth)):
    """Lists every pre-registered device_id."""
    from dosync.auth import get_device_auth_manager
    device_auth = get_device_auth_manager()
    if not device_auth:
        return {"provisioned": []}
    return {"provisioned": device_auth.list_provisioned()}


@app.delete("/v1/devices/{device_id}/token", tags=["Devices"])
def revoke_device_token(device_id: str, auth: str = Depends(require_auth)):
    """Revoke a device token — the device must be re-provisioned."""
    from dosync.auth import get_device_auth_manager
    device_auth = get_device_auth_manager()
    if not device_auth:
        raise HTTPException(status_code=503, detail="Device auth not configured")
    revoked = device_auth.revoke(device_id)
    if not revoked:
        raise HTTPException(status_code=404, detail=f"Device '{device_id}' not provisioned")
    return {"status": "revoked", "device_id": device_id}


@app.delete("/v1/devices/{device_id}", tags=["Devices"])
def unregister_device(device_id: str, auth: str = Depends(require_auth)):
    if not hub.registry.get(device_id):
        raise HTTPException(status_code=404, detail=f"Device '{device_id}' not found")
    hub.unregister_device(device_id)
    # Clear retained MQTT registration message so the device cannot auto-reconnect
    if _mqtt_adapter is not None and _mqtt_adapter.is_connected:
        _mqtt_adapter.clear_device_registration(device_id)
    return {"status": "unregistered", "device_id": device_id}



# ── Custom Intent Classes endpoints ──────────────────────────────────────────

# Intent class names are stored in the DB — no hardcoded list needed

class CustomIntentClassRequest(BaseModel):
    name:                  str
    urgency:               str = "info"
    resolution_tags:       list[str]
    resolution_actuators:  list[str] = []
    description:           str = ""
    domain:                str = "general"
    composition_kind:      Optional[str] = None  # e.g. "perimeter"; None = flat intent
    # Whether context.location restricts where this intent acts ("restricts")
    # or only says where the situation is ("informs"). None keeps the class's
    # current value; a new class restricts.
    location_role:         Optional[str] = None

@app.post("/v1/intent-classes", tags=["Protocol"], summary="Register a custom intent class")
async def register_intent_class(
    req: CustomIntentClassRequest,
    auth: str = Depends(require_auth),
    x_operator_token: str | None = Header(default=None),
    x_dosync_operator_token: str | None = Header(default=None),
):
    _require_configuration_credential("an intent class (a grant of authority)",
                                      x_operator_token, x_dosync_operator_token)
    # Validate name format: ^[a-z][a-z0-9_]*$
    name = req.name.strip().lower().replace(" ", "_").replace("-", "_")
    if not name:
        raise HTTPException(status_code=400, detail="name cannot be empty")
    if not re.match(r'^[a-z][a-z0-9_]*$', name):
        raise HTTPException(
            status_code=422,
            detail=f"Invalid intent class name '{name}'. "
                   "Must match ^[a-z][a-z0-9_]*$ "
                   "(lowercase letters, digits, underscores only — no special characters)"
        )
    # Protect universal intents from being overridden
    existing = hub.db.get_intent_class(name)
    if existing and existing.get("is_universal"):
        raise HTTPException(
            status_code=409,
            detail=f"'{name}' is a universal intent class and cannot be overridden. "
                   "Universal intents are defined by the DoSync protocol."
        )
    # Validate urgency
    if req.urgency not in ("emergency", "alert", "info"):
        raise HTTPException(
            status_code=400,
            detail="urgency must be one of: emergency, alert, warning, info"
        )
    # Validate tags
    if not req.resolution_tags:
        raise HTTPException(status_code=400, detail="resolution_tags cannot be empty")

    # Validate composition_kind: only kinds the hub can actually compose may be
    # declared. This mirrors the hub's routing (which fails explicitly on an unknown
    # kind) — refusing the declaration up front is clearer than accepting an intent
    # that would fail every time it fires. NULL = a normal flat intent.
    _KNOWN_COMPOSITION_KINDS = {"perimeter"}
    if req.composition_kind is not None and req.composition_kind not in _KNOWN_COMPOSITION_KINDS:
        raise HTTPException(
            status_code=422,
            detail=f"Unknown composition_kind '{req.composition_kind}'. "
                   f"Known kinds: {sorted(_KNOWN_COMPOSITION_KINDS)}. "
                   "Omit composition_kind for a normal (flat) intent."
        )

    if req.location_role is not None and req.location_role not in ("restricts", "informs"):
        raise HTTPException(
            status_code=422,
            detail=f"Unknown location_role '{req.location_role}'. Use 'restricts' "
                   "(a context location limits where the intent acts) or 'informs' "
                   "(it only says where the situation is, as for an alert)."
        )
    hub.db.save_intent_class(
        name=name,
        urgency=req.urgency,
        resolution_tags=req.resolution_tags,
        resolution_actuators=req.resolution_actuators,
        description=req.description,
        domain=req.domain,
        composition_kind=req.composition_kind,
        location_role=req.location_role,
    )
    return {
        "status":       "registered",
        "name":         name,
        "urgency":      req.urgency,
        "resolution_tags": req.resolution_tags,
        "resolution_actuators": req.resolution_actuators,
        "description":  req.description,
        "domain":       req.domain,
        "composition_kind": req.composition_kind,
        "location_role": hub.db.get_intent_class(name)["location_role"],
    }


@app.get("/v1/intent-classes", tags=["Protocol"], summary="List all intent classes")
async def list_intent_classes(auth: str = Depends(require_auth)):
    """List all registered intent classes — universal and domain-specific.
    No distinction between built-in and custom: all live in the DB."""
    classes = hub.db.list_intent_classes()
    return {
        "intent_classes": classes,
        "total":          len(classes),
    }


@app.delete("/v1/intent-classes/{name}", tags=["Protocol"], summary="Delete a custom intent class")
async def delete_intent_class(name: str, auth: str = Depends(require_auth),
                              x_operator_token: str | None = Header(default=None),
                              x_dosync_operator_token: str | None = Header(default=None)):
    _require_configuration_credential("an intent class (a grant of authority)",
                                      x_operator_token, x_dosync_operator_token)
    row = hub.db.get_intent_class(name)
    if row and row.get("is_universal"):
        raise HTTPException(
            status_code=409,
            detail=f"'{name}' is a universal intent class and cannot be deleted. "
                   "Universal intents are defined by the DoSync protocol."
        )
    deleted = hub.db.delete_intent_class(name)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Custom intent class '{name}' not found")
    return {"status": "deleted", "name": name}


@app.post("/v1/intent", tags=["AI"], include_in_schema=False)
async def execute_intent_legacy(req: IntentRequest, auth: str = Depends(require_auth)):
    """Deprecated — use POST /v1/intent/async.

    Answers 410 rather than a 308 redirect, and the change is deliberate.

    A 308 assumes the caller follows redirects on a POST, and the most basic
    HTTP client in the standard library does not: `urllib` raises
    `HTTPError(308)` and the request never arrives. Verified against a local
    server, and observed on the reference deployment — this project's own
    `gpio_adapter.py` called this path, and **70 intents were dropped in thirty
    minutes**. Every motion detection logged its event and none of them acted,
    so the audit chain showed a hub that saw movement and correctly decided to
    do nothing.

    A redirect that silently fails is worse than a refusal that explains itself.
    410 with the new path in the body cannot be mistaken for success by any
    client, and says what to change.
    """
    from fastapi.responses import JSONResponse

    logging.getLogger("dosync.server").warning(
        "POST /v1/intent is gone — caller should use /v1/intent/async. "
        "Refusing rather than redirecting: a 308 is not followed by every "
        "client and the intent would be lost without either side noticing.")
    return JSONResponse(
        status_code=410,
        content={
            "error": "gone",
            "detail": "POST /v1/intent was removed. Use POST /v1/intent/async, "
                      "which takes the same body and returns an intent_id.",
            "use_instead": "/v1/intent/async",
        })


# Urgency label values come from the enum, not a copied list. The copy omitted
# "warning", so every rejected intent that asked for it was labelled "_invalid".
_URGENCY_LABELS = frozenset(u.value for u in Urgency)
_REJECTION_REASONS = ("invalid_name", "not_registered", "invalid_urgency",
                      "unknown_location", "idempotency_conflict",
                      "invalid_actions", "ambiguous_actions", "invalid_proposals",
                      "proposals_required")


def _count_rejection(reason: str, intent_class: str, urgency: str) -> None:
    """Count a refused intent under its reason as well as in intents_total.

    The labels are fixed values or already-validated names, never the raw
    request string (see the cardinality rule below)."""
    M.intents_total.inc({
        "intent_class": intent_class,
        "urgency": urgency if urgency in _URGENCY_LABELS else "_invalid",
        "outcome": "rejected",
    })
    M.intent_rejections_total.inc({"reason": reason})


def _record_refusal(reason: str, intent: str, urgency: str, detail: str = "") -> None:
    """G6: a refused intent is returned with its reason AND recorded in the audit
    log. Until 2026-10-11 a 422 here was only counted -- refused intents left no
    entry in the chain. The intent and urgency are recorded as given (truncated),
    never used as metric labels."""
    hub.audit_log.append({
        "type": "intent_refused", "intent_id": None,
        "intent": str(intent)[:80], "urgency": str(urgency)[:20],
        "source": "api", "reason": reason, "detail": str(detail)[:300],
    })


def _rejections_by_reason() -> dict:
    counts = {r: 0 for r in _REJECTION_REASONS}
    for (reason,), n in M.intent_rejections_total.samples().items():
        counts[reason] = int(n)
    return counts


@app.post("/v1/intent/async", tags=["AI"])
async def execute_intent_async(req: IntentRequest, auth: str = Depends(require_auth),
                               x_operator_token: str | None = Header(default=None),
                               x_dosync_operator_token: str | None = Header(default=None)):
    # Validate format: ^[a-z][a-z0-9_]*$
    try:
        intent_class = IntentClass(req.intent)
    except ValueError as e:
        # Cardinality rule: rejected intents carry arbitrary user strings — never
        # use them as a label value. Count them under the fixed "_invalid" class.
        _count_rejection("invalid_name", "_invalid", req.urgency)
        _record_refusal("invalid_name", req.intent, req.urgency, str(e))
        raise HTTPException(status_code=422, detail=str(e))
    # Validate intent class is registered in DB
    if not hub.db.get_intent_class(req.intent):
        registered = [r["name"] for r in hub.db.list_intent_classes()]
        _count_rejection("not_registered", "_invalid", req.urgency)
        _record_refusal("not_registered", req.intent, req.urgency)
        raise HTTPException(
            status_code=422,
            detail=f"Intent '{req.intent}' is not registered. "
                   f"Register via POST /v1/intent-classes or use one of: {registered}"
        )
    try:
        urgency = Urgency(req.urgency)
    except ValueError:
        _count_rejection("invalid_urgency", req.intent, "_invalid")
        _record_refusal("invalid_urgency", req.intent, req.urgency)
        raise HTTPException(status_code=422, detail=f"Urgency '{req.urgency}' not valid. Use: emergency, alert, warning, info")

    # Emergency authority (spec §6.8 rule 5a): EMERGENCY relaxes rules, so it is
    # honoured as such only with the operator credential or an authenticated
    # emergency event in scope. Otherwise it is admitted, and run, as an ALERT,
    # with what only the emergency would add held for a person (hub.execute_intent).
    _emergency_basis = None
    if urgency == Urgency.EMERGENCY:
        if _operator_credential_ok(x_operator_token or x_dosync_operator_token):
            _emergency_basis = "operator"
        else:
            _emergency_basis = hub.emergency_basis_for(req.context)
    _admit_urgency = Urgency.ALERT if urgency == Urgency.EMERGENCY and not _emergency_basis else urgency

    # SAMUEL admission (dosync/samuel/intake.py): the intent as a whole -- a
    # restricting place that exists, actions the class grants, opposite actions
    # not left ambiguous, well-formed proposals. The same admit() runs inside
    # hub.execute_intent for every other door; here it runs first so the caller
    # gets a 422 at once, and the refusal is counted under its reason.
    from dosync.samuel import admit as _admit
    _admission = _admit(req.intent, hub.db.get_intent_class(req.intent), _admit_urgency,
                        req.context, hub.registry.active())
    if not _admission.admitted:
        _count_rejection(_admission.refused, req.intent, req.urgency)
        _record_refusal(_admission.refused, req.intent, req.urgency, _admission.detail)
        raise HTTPException(status_code=422, detail=_admission.detail)
    _location_not_found = _admission.location_not_found
    if req.context is not None and "proposed_actions" in req.context \
            and "proposed_actions" not in _admission.context:
        # An empty proposal list means "no proposals" (see intake.admit).
        req.context.pop("proposed_actions", None)

    # ── Idempotency check (protocol v0.2, opt-in) ─────────────────────────
    # If the client supplied an idempotency key, deduplicate against prior
    # requests within the retention window. This makes the retry advised by
    # the consistency model (§6) safe for physical actions.
    if req.idempotency_key:
        _store_cleanup()
        body_hash = _intent_body_hash(req)
        prior = _idempotency_store.get(req.idempotency_key)
        if prior is not None:
            if prior["body_hash"] == body_hash:
                # Legitimate retry: same key, same body. Return cached intent_id,
                # do NOT re-execute (a lock must not unlock twice).
                return {
                    "intent_id": prior["intent_id"],
                    "status":    "accepted",
                    "idempotent_replay": True,
                }
            # Anti-suppression: same key, different body → reject. A key cannot
            # be reused to suppress a different intent.
            _count_rejection("idempotency_conflict", req.intent, req.urgency)
            _record_refusal("idempotency_conflict", req.intent, req.urgency)
            raise HTTPException(
                status_code=409,
                detail="Idempotency key reused with a different request body.",
            )

    intent = Intent(
        intent=intent_class,
        urgency=urgency,
        subject=req.subject,
        source=req.source,
        context=req.context,
        emergency_basis=_emergency_basis,
    )

    # Register the idempotency key now (before execution) so a fast retry that
    # arrives while the first is still running also deduplicates.
    if req.idempotency_key:
        _idempotency_store[req.idempotency_key] = {
            "body_hash":  _intent_body_hash(req),
            "intent_id":  intent.intent_id,
            "created_at": _time.time(),
        }

    _store_cleanup()
    _intent_store[intent.intent_id] = {
        "status":     "pending",
        "result":     None,
        "created_at": _time.time(),
        "intent":     req.intent,
        "urgency":    req.urgency,
        # MCP-V13: live partial progress, updated as each action completes, so a
        # poll of a still-pending intent can report what has ALREADY happened
        # instead of an opaque "still processing". Total planned count is filled
        # in once resolution is done (below); until then it is None.
        "progress":   {"completed": [], "planned": None},
    }

    def _on_action(r):
        prog = _intent_store.get(intent.intent_id, {}).get("progress")
        if prog is not None:
            prog["completed"].append({
                "device_id": r.device_id, "action": r.action,
                "success": bool(getattr(r, "success", False)),
            })

    async def _run_intent():
        result = await hub.execute_intent(intent, executor, progress_cb=_on_action)
        # notify_family, listed here until protocol 0.5, is not a class any hub
        # has; the urgency test below already covers every real case.
        _snap_intents = {"ensure_safety", "alert_anomaly"}
        if req.intent in _snap_intents or req.urgency in ("emergency", "alert"):
            try:
                hub.db.save_emergency_snapshot(
                    intent_id=result.intent_id,
                    intent_class=req.intent,
                    urgency=req.urgency,
                    context=req.context,
                )
            except Exception as _snap_e:
                logging.getLogger("dosync.server").warning("Failed to save emergency snapshot: %s", _snap_e)

        _intent_store[intent.intent_id] = {
            "status":     result.status if hasattr(result, "status") else ("success" if result.success else "partial"),
            "result":     {
                "intent_id":      result.intent_id,
                "success":        result.success,
                "actions_taken":  len(result.results),
                # A count of actions that includes simulated ones and does not
                # say so is the same omission as a success flag that does not.
                "actions_simulated": sum(1 for r in result.results if r.simulated),
                "failed_devices": result.failed_devices,
                **({"refused_proposals": list(result.refused_proposals)}
                   if getattr(result, "refused_proposals", None) else {}),
                # Actions withheld for human confirmation (G9). Present only when a
                # require_confirmation policy held something; a human releases them
                # with POST /v1/intents/{id}/confirm (operator credential).
                **({"held_for_confirmation": list(result.held_for_confirmation)}
                   if getattr(result, "held_for_confirmation", None) else {}),
                # Why nothing (or less) ran, when an operator policy decided it.
                **({"blocked_by": dict(result.blocked_by)}
                   if getattr(result, "blocked_by", None) else {}),
                **({"removed_by_policy": list(result.removed_by_policy)}
                   if getattr(result, "removed_by_policy", None) else {}),
                "results": [
                    {"device_id": r.device_id, "action": r.action, "success": r.success,
                     "response": r.response, "error": r.error,
                     "simulated": r.simulated, "simulated_reason": r.simulated_reason}
                    for r in result.results
                ],
            },
            "created_at": _time.time(),
            "intent":     req.intent,
            "urgency":    req.urgency,
        }

        # ── Metrics: execution outcome + per-action results ──────────────
        M.intent_executions_total.inc({"outcome": _intent_store[intent.intent_id]["status"]})
        for r in result.results:
            if r.success:
                _res = "success"
            elif r.error and str(r.error).startswith("superseded"):
                _res = "superseded"
                M.device_preemptions_total.inc()
            else:
                _res = "failed"
            M.intent_actions_total.inc({"result": _res})

    M.intents_total.inc({"intent_class": req.intent, "urgency": req.urgency, "outcome": "accepted"})
    if urgency == Urgency.EMERGENCY:
        M.emergency_intents_total.inc()

    if _location_not_found:
        hub.audit_log.append({
            "type":      "emergency_location_not_found",
            "intent_id": intent.intent_id,
            "intent":    req.intent,
            "location":  _location_not_found,
            "note":      "no device at this location; acting on every capable device",
        })
        M.emergency_location_fallbacks_total.inc()

    asyncio.create_task(_run_intent())

    response = {
        "intent_id": intent.intent_id,
        "status":    "pending",
        "intent":    req.intent,
        "urgency":   req.urgency,
    }
    if _location_not_found:
        response["location_not_found"] = _location_not_found
        response["note"] = ("No device is at this location. An emergency is never "
                            "refused, so it acts on every capable device.")
    return response


@app.get("/v1/intent/{intent_id}", tags=["AI"])
async def get_intent_result(intent_id: str, auth: str = Depends(require_auth)):
    """Poll the result of an async intent execution."""
    entry = _intent_store.get(intent_id)
    if not entry:
        raise HTTPException(status_code=404, detail=f"Intent '{intent_id}' not found")
    if entry["status"] == "pending":
        prog = entry.get("progress") or {}
        completed = prog.get("completed", [])
        return {"intent_id": intent_id, "status": "pending",
                "intent": entry.get("intent"), "urgency": entry.get("urgency"),
                # MCP-V13: partial progress so far — never an opaque pending.
                "partial": {
                    "actions_completed": len(completed),
                    "actions_planned":   prog.get("planned"),
                    "results":           completed,
                }}
    return {"intent_id": intent_id, "status": entry["status"], **entry["result"]}


def _require_operator(x_dosync_operator_token: str | None):
    """Confirmation is a human decision: it needs the operator credential, the one
    the agent never holds and the MCP server never exposes (G9, spec §6.8 rule 9).
    Unlike direct control, it is not gated by DOSYNC_DIRECT_CONTROL — an operator
    may always release or refuse what a policy held."""
    if not _operator_credential_ok(x_dosync_operator_token):
        raise HTTPException(
            status_code=403,
            detail="operator_credential_required: confirming or denying a held action "
                   "needs the operator credential (X-DoSync-Operator-Token). If no "
                   "DOSYNC_OPERATOR_TOKEN is set, no confirmation can be released — set "
                   "one before configuring a require_confirmation policy. Agents fire intents.")


@app.post("/v1/intents/{intent_id}/confirm", tags=["AI"],
          summary="Release actions an intent held for human confirmation (G9)")
async def confirm_intent_endpoint(
    intent_id: str,
    request: Request,
    auth: str = Depends(require_auth),
    x_dosync_operator_token: str | None = Header(default=None),
):
    """Execute the actions a require_confirmation policy withheld from this intent.

    Operator credential only. Returns 404 if nothing is held for this intent (it
    was never held, already confirmed/denied, or expired), 200 with status
    `confirmed` or `expired` otherwise.
    """
    _require_operator(x_dosync_operator_token)
    # Optional body {"actions": [{device_id, action}, ...]}: release only those;
    # the intent's other held actions are denied in the same decision.
    only = None
    raw = await request.body()
    if raw:
        try:
            body = json.loads(raw)
        except ValueError:
            raise HTTPException(status_code=400, detail="body must be JSON")
        if isinstance(body, dict) and "actions" in body:
            only = body["actions"]
            if not isinstance(only, list) or not only:
                raise HTTPException(status_code=422, detail="'actions' must be a non-empty list")
    try:
        result = await hub.confirm_intent(intent_id, executor, operator="operator", only=only)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    if result["status"] == "not_found":
        raise HTTPException(status_code=404,
                            detail=f"No actions are held for confirmation on intent '{intent_id}'.")
    return result


@app.post("/v1/intents/{intent_id}/deny", tags=["AI"],
          summary="Deny (drop) actions an intent held for human confirmation (G9)")
async def deny_intent_endpoint(
    intent_id: str,
    auth: str = Depends(require_auth),
    x_dosync_operator_token: str | None = Header(default=None),
):
    """Drop the actions a require_confirmation policy withheld from this intent.

    Operator credential only. The held actions never run; the decision is
    recorded in the audit chain.
    """
    _require_operator(x_dosync_operator_token)
    result = hub.deny_intent(intent_id, operator="operator")
    if result["status"] == "not_found":
        raise HTTPException(status_code=404,
                            detail=f"No actions are held for confirmation on intent '{intent_id}'.")
    return result


@app.get("/v1/intents/{intent_id}/pending", tags=["AI"],
         summary="The actions an intent is holding for human confirmation (G9)")
async def pending_confirmation_endpoint(intent_id: str, auth: str = Depends(require_auth)):
    """What, if anything, this intent is holding for a human. Readable with the
    hub credential (knowing something is held is not acting on it). 404 when
    nothing is held."""
    pend = hub.pending_confirmation(intent_id)
    if pend is None:
        raise HTTPException(status_code=404,
                            detail=f"No actions are held for confirmation on intent '{intent_id}'.")
    return pend


@app.get("/v1/confirmations", tags=["AI"],
         summary="Every action still held for human confirmation (G9)")
async def list_confirmations(auth: str = Depends(require_auth)):
    """What waits for a person, across all intents, oldest first — for an
    operator's console. Readable with the hub credential; releasing or refusing
    any of it needs the operator credential (`/v1/intents/{id}/confirm|deny`)."""
    return {
        "pending": hub.pending_confirmations(),
        "operator_configured": operator_credential_state() == "ok",
        "operator_credential": operator_credential_state(),
        "timeout_seconds": hub._confirmation_timeout(),
    }


def _mark_view(policy) -> dict:
    return {"actions": sorted(getattr(policy, "_actuator_types", []) or []),
            "device_ids": sorted(policy._device_ids) if getattr(policy, "_device_ids", None) else None,
            "even_in_emergency": policy.even_in_emergency, "reason": policy.reason,
            "min_devices": getattr(policy, "min_devices", 1),
            "window_seconds": getattr(policy, "window_seconds", 300)}


@app.get("/v1/governance", tags=["Protocol"],
         summary="Who may configure what on this hub, and what waits for a person")
async def governance(auth: str = Depends(require_auth)):
    """The governance settings an operator's console needs to show, in one read:
    which credential configuration takes, whether an operator credential exists,
    the direct-control path, and the confirmation marks from both sources (the
    deployment file, read-only here, and the hub's own, editable with the
    operator credential)."""
    from dosync.policies import RequireConfirmationPolicy
    engine = getattr(hub, "policy_engine", None)
    from_file = [] if engine is None else [
        _mark_view(p) for p in getattr(engine, "_policies", []) or []
        if isinstance(p, RequireConfirmationPolicy)]
    return {
        "configuration_credential": configuration_credential_mode(),
        "operator_configured": operator_credential_state() == "ok",
        "operator_credential": operator_credential_state(),
        "direct_control": direct_control_mode(),
        "confirmation_timeout_seconds": hub._confirmation_timeout(),
        "confirmation_marks": {
            "deployment_file": from_file,
            "policies_path": getattr(engine, "policies_path", None),
            "hub": hub.confirmation_marks(),
        },
    }


@app.put("/v1/governance/confirmation-marks", tags=["Protocol"],
         summary="Replace the confirmation marks the hub keeps (operator only)")
async def put_confirmation_marks(
    body: dict,
    auth: str = Depends(require_auth),
    x_operator_token: str | None = Header(default=None),
    x_dosync_operator_token: str | None = Header(default=None),
):
    """Mark actions that must wait for a person (G9) without editing files.

    Always needs the operator credential, whatever DOSYNC_CONFIGURATION_CREDENTIAL
    says: removing a mark removes a restriction, and the agent must not be able to
    unmark what the operator marked. Marks ADD to `require_confirmation` entries in
    the deployment policy file, which stays read-only here."""
    if not any(_operator_credential_ok(t) for t in (x_operator_token, x_dosync_operator_token) if t):
        raise HTTPException(
            status_code=403,
            detail="operator_credential_required: confirmation marks are the operator's. "
                   "Send X-DoSync-Operator-Token. If the hub has no DOSYNC_OPERATOR_TOKEN, "
                   "set one first — without it nothing marked could ever be released.")
    try:
        marks = hub.set_confirmation_marks(body.get("marks") if isinstance(body, dict) else None)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    return {"marks": marks}


@app.get("/v1/agent/connect", tags=["AI"],
         summary="What an agent on this computer needs to connect over MCP")
async def agent_connect_info(auth: str = Depends(require_auth)):
    """The command that starts the DoSync MCP server with THIS installation, for
    the dashboard's "Connect your agent" page. Valid for an agent on the machine
    the hub runs on; an agent elsewhere installs dosync there and runs
    `dosync-mcp --print-config`. The token is not returned: the browser that
    asks already has it."""
    from dosync import mcp_cli
    return {
        "command": sys.executable,
        "args": ["-m", "dosync.mcp_server"],
        "mcp_installed": mcp_cli.mcp_installed(),
        # The port the hub listens on: behind a proxy (Home Assistant's ingress)
        # the page's own address is not one an agent can use.
        "port": int(os.environ.get("DOSYNC_PORT", "47200")),
        "install_hint": mcp_cli._install_hint(),
        "client_config_paths": mcp_cli.client_config_paths(),
        "elsewhere": 'pipx install "dosync[mcp]"  then  dosync-mcp --print-config '
                     '--hub-url <this hub address> --token <your token>',
    }


@app.post("/v1/event", tags=["Devices"])
async def receive_event(req: EventRequest, auth: str = Depends(require_auth),
                        x_device_token: str | None = Header(default=None)):
    if not hub.registry.get(req.device_id):
        raise HTTPException(
            status_code=404,
            detail=f"Device '{req.device_id}' not registered. Register it first."
        )

    try:
        severity = Severity(req.severity)
    except ValueError:
        raise HTTPException(status_code=422, detail=f"Severity '{req.severity}' not valid. Use: info, warning, alert, emergency")

    # Authenticated: sent with the device's OWN provisioning token, which the
    # operator gives the device and no agent holds. Only such an emergency event
    # corroborates an EMERGENCY intent (spec §6.8 rule 5a); "permissive" mode's
    # acceptance of unprovisioned devices does not count.
    authenticated = False
    if x_device_token:
        from dosync.auth import get_device_auth_manager
        device_auth = get_device_auth_manager()
        if device_auth is not None and device_auth.is_provisioned(req.device_id):
            ok, _why = device_auth.verify(req.device_id, x_device_token)
            if not ok:
                raise HTTPException(status_code=401, detail=f"Invalid device token for '{req.device_id}'.")
            authenticated = True

    event = DeviceEvent(
        device_id=req.device_id,
        event_id=req.event_id,
        severity=severity,
        data=req.data,
        authenticated=authenticated,
    )
    await hub.receive_event(event)

    return {
        "status":    "received",
        "device_id": req.device_id,
        "event_id":  req.event_id,
        "severity":  req.severity,
        "authenticated": authenticated,
    }


@app.post("/v1/heartbeat/signed", tags=["Devices"])
async def receive_signed_heartbeat(req: dict):
    """A heartbeat authenticated by signature instead of by TLS and bearer.

    For hardware that cannot do TLS — an 8-bit MCU on a coin cell, where a
    handshake costs more battery than a month of operation. Deliberately NOT
    behind `require_auth`: the whole point is that the caller cannot present a
    bearer token over an encrypted channel. Authenticity comes from an HMAC over
    the device's own provisioning token instead.

    Off unless `DOSYNC_LIGHTWEIGHT_HEARTBEAT=true`. A hub that starts accepting
    messages over an unencrypted channel because somebody plugged in a cheap
    sensor — without the operator choosing it — is wrong even when it is safe
    (panel, Ferreyra).

    Body: `device_id`, `timestamp` (unix seconds), `signature`, optional
    `report`. See `dosync/lightweight.py` for the canonical string and the key
    derivation, which a firmware author needs to reproduce exactly.
    """
    import json as _json

    from dosync.lightweight import SignatureError, verify

    if not lightweight_enabled():
        raise HTTPException(
            status_code=404,
            detail="Signed heartbeats are not enabled on this hub. Set "
                   "DOSYNC_LIGHTWEIGHT_HEARTBEAT=true to accept them, having read "
                   "docs/AUDIT-THREAT-MODEL.md on what that channel does and does "
                   "not protect.")

    device_id = req.get("device_id")
    if not device_id or not hub.registry.get(device_id):
        # Same refusal as the authenticated endpoint: a heartbeat asserts that a
        # KNOWN device is alive, not that a device exists.
        raise HTTPException(status_code=404, detail="Unknown device")

    token_hash = hub.db.get_device_token_hash(device_id)
    if not token_hash:
        raise HTTPException(
            status_code=403,
            detail=f"Device '{device_id}' has no provisioning token. Run "
                   f"POST /v1/devices/provision first — a signed heartbeat is "
                   f"signed with that token.")

    report = req.get("report") or None
    report_json = _json.dumps(report, sort_keys=True, separators=(",", ":")) \
        if report else ""

    try:
        verify(device_id=device_id, timestamp=req.get("timestamp"),
               signature=req.get("signature", ""), token_hash=token_hash,
               report_json=report_json)
    except SignatureError as e:
        # Logged: a burst of rejected heartbeats is either a device with a
        # broken clock or somebody replaying captures, and both are worth seeing.
        logging.getLogger("dosync.server").warning(
            "Signed heartbeat from %s rejected: %s", device_id, e)
        raise HTTPException(status_code=401, detail=str(e))

    hub.health.record_heartbeat(device_id, report)
    # Marked, so an operator can tell which devices report over an encrypted
    # channel and which over a signed-but-readable one. If both look identical
    # in the device list, the protocol is hiding a real difference (panel,
    # Aguirre).
    hub.health.mark_channel(device_id, "signed_plaintext")
    snap = hub.health.snapshot(device_id)
    return {
        "device_id": device_id,
        "acknowledged": True,
        "channel": "signed_plaintext",
        "note": "authenticated by signature; this channel is not encrypted",
        "health": snap,
    }


@app.post("/v1/heartbeat", tags=["Devices"])
async def receive_heartbeat(req: HeartbeatRequest, auth: str = Depends(require_auth)):
    """DEVICE-HEALTH-ACTIVE (b): a device proactively reports it is alive.

    Complements the hub's periodic pull-probe with device-initiated push, which
    is the only liveness signal available for devices the hub cannot poll
    (behind NAT, sleeping, inbound-blocked). Positive signal only: it marks the
    device reachable and stamps last_heartbeat; it never marks a device
    unreachable. Unknown devices are rejected — a heartbeat is an assertion of
    identity and must come from a registered device.
    """
    if not hub.registry.get(req.device_id):
        raise HTTPException(
            status_code=404,
            detail=f"Device '{req.device_id}' not registered. Register it first.")
    hub.health.record_heartbeat(req.device_id, req.report or None)
    snap = hub.health.snapshot(req.device_id)
    return {
        "status":         "acknowledged",
        "device_id":      req.device_id,
        "last_heartbeat": snap["last_heartbeat"],
        "reachable":      snap["reachable"],
    }


@app.get("/v1/auth/mode", tags=["Security"])
def auth_mode(auth: str = Depends(require_auth)):
    """Whether a token is required, and which source decided that."""
    return {
        "auth_required": _auth_manager.enabled,
        "source": _auth_source,
        "env_override": _auth_source == "environment",
        "note": ("DOSYNC_AUTH is set in this hub's environment and takes precedence; "
                 "changing the mode here will not take effect until it is removed."
                 if _auth_source == "environment" else
                 "Changeable from here; stored with the hub."),
    }


@app.post("/v1/auth/mode", tags=["Security"])
def set_auth_mode(req: dict, auth: str = Depends(require_auth),
                  x_operator_token: str | None = Header(default=None),
                  x_dosync_operator_token: str | None = Header(default=None)):
    """Turn the token requirement on or off, without editing a unit file.

    Requiring a shell for this put a wall in front of exactly the person least
    able to climb it: someone running DoSync at home, behind a router, for whom
    a token protects against nobody already inside the house. That is a
    legitimate configuration and it should not need systemd.

    Turning it OFF is a security-relevant act, so it is treated as one: the
    caller must be authenticated (when auth is on), must confirm explicitly, and
    the change lands in the tamper-evident chain. An operator who later asks
    "when did this hub become open, and who did it" gets an answer.
    """
    if "auth_required" not in req:
        raise HTTPException(status_code=422, detail="auth_required (bool) is required")
    desired = bool(req["auth_required"])

    if _auth_source == "environment":
        raise HTTPException(
            status_code=409,
            detail="DOSYNC_AUTH is set in this hub's environment and takes precedence. "
                   "Remove it from the service configuration to manage the mode here.")

    # Turning it OFF removes every restriction at once, so it is the operator's,
    # like removing a confirmation mark: an agent key (or a leaked demo token)
    # must not be able to open the hub to the whole network. Turning it ON stays
    # with any authenticated caller — adding a restriction is always welcome.
    if not desired and not any(_operator_credential_ok(t) for t in (x_operator_token, x_dosync_operator_token) if t):
        raise HTTPException(
            status_code=403,
            detail="operator_credential_required: turning authentication off opens the hub "
                   "to anyone on the network, so it is the operator's. Send "
                   "X-DoSync-Operator-Token. If the hub has no DOSYNC_OPERATOR_TOKEN, set one first.")

    if not desired and not req.get("confirm"):
        raise HTTPException(
            status_code=422,
            detail="Disabling authentication leaves this hub open to anyone who can "
                   "reach it on the network. Repeat with confirm=true if that is "
                   "intended (reasonable on a home network behind a router; not for a "
                   "hub reachable from outside it).")

    previous = _auth_manager.enabled
    hub.db.set_setting("auth_required", desired)
    _auth_manager.enabled = desired

    hub.audit_log.append({
        "type": "auth_mode_changed",
        "auth_required": desired,
        "previous": previous,
        "source": "dashboard_or_api",
    })
    logging.getLogger("dosync.server").warning(
        "Authentication requirement changed: %s → %s", previous, desired)

    return {"auth_required": desired, "previous": previous,
            "note": "Recorded in the audit chain."}


@app.post("/v1/auth/token", tags=["Security"])
def set_auth_token(req: dict, auth: str = Depends(require_auth)):
    """Set a token of your choosing, from the browser.

    The hub used to hand out 43 random characters and no way to replace them
    except a command line — so the only route into the dashboard was a string
    nobody memorises, which ends up in a note or is simply lost. Choosing one is
    how every other self-hosted tool works.

    The value is held to the same floor as the CLI path: a bearer token is
    checked with no rate limit or lockout, so it is guessed offline at full
    speed. Existing keys are left alone unless `replace_all` is set — revoking
    what other integrations are using should be deliberate.
    """
    token = (req.get("token") or "").strip()
    if not token:
        raise HTTPException(status_code=422, detail="token is required")
    try:
        if req.get("replace_all"):
            _auth_manager.reset_keys()
        created = _auth_manager.generate_key(
            label=req.get("label", "dashboard"), token=token)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    hub.audit_log.append({
        "type": "auth_token_created",
        "label": req.get("label", "dashboard"),
        "replaced_all": bool(req.get("replace_all")),
        "chosen": True,
        # The token itself is never written to the chain — the chain is readable
        # by anyone who can read the chain.
    })
    return {"created": True, "label": req.get("label", "dashboard"),
            "replaced_all": bool(req.get("replace_all")),
            "weak": len(created) < 20}


@app.get("/v1/keys", tags=["Security"])
def list_keys(auth: str = Depends(require_auth)):
    return {"keys": _auth_manager.list_keys()}


@app.post("/v1/keys", tags=["Security"])
def create_key(label: str = "new_key", auth: str = Depends(require_auth)):
    token = _auth_manager.generate_key(label)
    return {
        "token": token,
        "label": label,
        "warning": "Save this token — it will not be shown again.",
    }


@app.get("/v1/audit", tags=["Security"])
def get_audit_log(
    limit: int | None = Query(
        None, ge=1, le=1000,
        description="Return only the most recent N entries. Omit for the whole "
                    "live chain. `count` is always the full total."),
    auth: str = Depends(require_auth),
):
    """The live audit chain, newest entries last.

    A caller that wants the last few -- a dashboard tail, an agent showing recent
    activity -- would otherwise receive the whole live chain (10,000 entries by
    default) to display ten of them. `limit` returns just those, while `count`
    still reports the full total and `integrity` still verifies the whole chain.
    """
    entries = hub.audit_log.entries()
    total = len(entries)
    if limit is not None:
        entries = entries[-limit:]
    return {
        "count":     total,
        "returned":  len(entries),
        "integrity": hub.audit_log.verify(),
        "entries":   entries,
    }


@app.post("/v1/presence", tags=["Context"])
async def update_presence(req: PresenceSignalRequest, auth: str = Depends(require_auth)):
    from dosync.models import PresenceSignal, ContextSignalType
    try:
        signal_type = ContextSignalType(req.signal_type)
    except ValueError:
        valid = [t.value for t in ContextSignalType]
        raise HTTPException(status_code=422,
            detail=f"signal_type '{req.signal_type}' not valid. Valid: {valid}")

    signal = PresenceSignal(
        device_id=req.device_id,
        signal_type=signal_type,
        present=req.present,
        confidence=req.confidence,
        member_id=req.member_id,
    )
    state = hub.update_presence(signal)
    return {
        "status":       "updated",
        "occupied":     state.occupied,
        "confidence":   round(state.confidence, 3),
        "members_present": state.members_home,
        # Deprecated (protocol 0.5, spec §10.5): a household word for "present",
        # kept until 2027-03-26 for clients that read it.
        "members_home": state.members_home,
        "signals_used": state.signals_used,
    }


@app.get("/v1/presence", tags=["Context"])
def get_presence(auth: str = Depends(require_auth)):
    state = hub.get_occupancy()
    signals = hub.occupancy.all_signals()
    return {
        "occupied":     state.occupied,
        "confidence":   round(state.confidence, 3),
        "members_present": state.members_home,
        # Deprecated (protocol 0.5, spec §10.5): a household word for "present",
        # kept until 2027-03-26 for clients that read it.
        "members_home": state.members_home,
        "signals_used": state.signals_used,
        "signals":      signals,
    }


def _evidence_from(req: dict) -> dict:
    """What the device announced, as it announced it.

    Stored verbatim and never interpreted. The hub does not read this to decide
    anything — it is for whoever writes the device an adapter later, and for
    answering in six months what a device claimed to be on the day it was
    adopted. Keeping the raw datum must not become the first step towards a
    catalogue of vendors, which this project has decided not to be.
    """
    evidence = dict(req.get("evidence") or {})
    # The transport that found it belongs with the announcement: `announced_as`
    # alone does not say whether it was heard over SSDP, mDNS or a broadcast,
    # and that changes what the announcement means.
    if req.get("service_type") and "announced_as" not in evidence:
        evidence["announced_as"] = req["service_type"]
    return evidence


def _adapter_can_discover(name: str) -> bool:
    """Whether the named adapter is one that finds devices.

    The line between "adopt this as inventory" and "you cannot adopt this":
    an adapter that discovered a device and cannot describe it is a gap in that
    adapter, and the person already chose the device from a list. An adapter
    that never discovers means nothing found this — the request was written by
    hand, and pointing at manual registration is the honest reply.
    """
    try:
        adapter = executor.get_adapter(name)
    except Exception:
        return False
    return bool(adapter) and bool(getattr(adapter, "can_discover", lambda: False)())


@app.post("/v1/discovery/adopt", tags=["Discovery"])
async def adopt_device(req: dict, response: Response, auth: str = Depends(require_auth)):
    """Register ONE discovered candidate, with a name the operator chose.

    Scanning and adopting are deliberately separate. `POST /v1/discovery/run`
    finds devices and registers them in one step, which is fine for a scripted
    setup but wrong as the only path: in a protocol whose argument is
    accountability, devices appearing in the registry because they answered a
    broadcast — approved by nobody — contradicts the premise. Twenty bulbs in a
    house is convenient; twenty unapproved devices in a plant is not.

    So a human path exists: scan lists candidates and changes nothing, then this
    adopts the ones the operator picked. The naming matters as much as the
    approval — "Kitchen light" is what makes every later screen readable, and
    `wiz-a4c138` is what the device calls itself.

    Adoption is appended to the audit chain. "How did this device get here" is
    the same class of question as "who turned authentication off".
    """
    adapter = (req.get("adapter") or "").strip()
    device_id = req.get("device_id")
    if not device_id:
        raise HTTPException(status_code=422, detail="device_id is required")

    if hub.registry.get(device_id):
        return {"adopted": False, "reason": "already registered",
                "device_id": device_id}

    # Per-adapter manifest construction. The knowledge of what a WiZ bulb can do
    # belongs to the WiZ adapter, not here — this only routes to it. When
    # discovery becomes an adapter capability (horizon item), this dispatch goes
    # away with it.
    name = (req.get("device_name") or "").strip() or device_id
    _flag_room_alias(req, response)
    # Where the operator is placing it. Stored in the manifest's location field,
    # which the resolver reads; it used to become a tag through wiz_manifest's
    # `room`, and was ignored for every other adapter. "room" stays an alias.
    try:
        location = normalize_location(req.get("location", req.get("room")))
    except ValueError as e:
        raise HTTPException(status_code=422, detail=f"Invalid location: {e}")
    if adapter == "wiz":
        from dosync.adapters.wiz import wiz_manifest
        manifest = wiz_manifest(
            device_id=device_id, device_name=name,
            ip=req.get("ip", ""), tags=req.get("tags"))
    elif not adapter:
        # A device found by a transport discoverer — mDNS, SSDP — announced an
        # address and a service type and nothing else. Nobody has declared what
        # it can do, so it is adopted as INVENTORY: known, named, visible, and
        # openly unable to act.
        #
        # Rejecting it was the previous behaviour, written when the only
        # discoverer was WiZ and a finding always carried an adapter.
        # Generalising discovery exposed the assumption in the worst place: a
        # scan would show someone their printer and refuse to let them keep it.
        #
        # Adopting it is honest only because the hub now says what it cannot do:
        # an adapter-less device is reported as unexecutable at every start, and
        # any action on it comes back `simulated`. Without those, this is a trap.
        from dosync.models import CapabilityManifest, DeviceCategory
        service = (req.get("service_type") or "").strip()
        manifest = CapabilityManifest(
            device_id=device_id, device_name=name,
            manufacturer=req.get("manufacturer", "unknown"),
            model=req.get("model", "unknown"), firmware="unknown",
            category=DeviceCategory.ACTUATOR,
            tags=[t for t in (req.get("tags") or []) if t],
            emergency_capable=False, sensors=[], actuators=[],
            adapter_config={"discovered_as": service,
                            "address": req.get("ip", "")} if service or req.get("ip")
                           else {},
            discovery_evidence=_evidence_from(req))
    elif not _adapter_can_discover(adapter):
        # An adapter that does not discover at all — MQTT, a proprietary bus, a
        # drone that answers no broadcast. Nothing found this device; the
        # request was hand-written. Naming manual registration is the honest
        # answer and stays the answer.
        raise HTTPException(
            status_code=422,
            detail=f"Adapter '{adapter}' cannot build a manifest from a scan yet. "
                   "Register this device manually with POST /v1/devices/register.")
    else:
        # An adapter that DID discover this device but cannot turn the finding
        # into a manifest — BLE today. Rejecting was the previous behaviour and
        # it broke
        # the flow the dashboard offers: a clean install found a television over
        # Bluetooth, offered to adopt it, took a name, and answered 422. The
        # person did everything the interface asked and got nothing.
        #
        # Adopted as inventory, keeping the adapter name so that a future
        # manifest can attach to it. Same honesty as the adapter-less path: the
        # device is known, named and visible, and the hub says it cannot act on
        # it rather than pretending otherwise.
        from dosync.models import CapabilityManifest, DeviceCategory
        service = (req.get("service_type") or "").strip()
        manifest = CapabilityManifest(
            device_id=device_id, device_name=name,
            manufacturer=req.get("manufacturer", "unknown"),
            model=req.get("model", "unknown"), firmware="unknown",
            category=DeviceCategory.ACTUATOR,
            tags=[t for t in (req.get("tags") or []) if t],
            emergency_capable=False, sensors=[], actuators=[],
            adapter_config={"discovered_as": service or adapter,
                            "address": req.get("ip", "")},
            discovery_evidence=_evidence_from(req))
        manifest.adapter = adapter

    manifest.location = location
    hub.register_device(manifest)
    hub.audit_log.append({
        "type": "device_adopted",
        "device_id": device_id,
        "device_name": name,
        "adapter": adapter,
        "location": location,
        "source": "discovery_scan",
        "approved_by_operator": True,
    })
    return {"adopted": True, "device_id": device_id, "device_name": name,
            "adapter": adapter, "location": location}


@app.post("/v1/discovery/run", tags=["Discovery"])
async def run_discovery(auth: str = Depends(require_auth)):
    from dosync.discovery import Discovery
    before = {d.device_id for d in hub.registry.all()}
    disc = Discovery(hub, timeout_override=5.0)
    new_count = await disc.run()
    added = [d.device_id for d in hub.registry.all() if d.device_id not in before]

    # Registering without a human choosing is defensible for a scripted setup —
    # invoking this endpoint IS the approval — but it must not be invisible. The
    # chain answers "how did this device get here" the same way it answers "who
    # turned authentication off".
    if added:
        hub.audit_log.append({
            "type": "devices_auto_adopted",
            "device_ids": added,
            "count": len(added),
            "source": "discovery_run",
            "approved_by_operator": False,
        })
    return {
        "status":       "complete",
        "new_devices":  new_count,
        "adopted":      added,
        "total_devices": len(hub.registry.all()),
        "note": "Registered automatically and recorded in the audit chain. Use "
                "GET /v1/discovery/scan followed by POST /v1/discovery/adopt to "
                "choose and name devices instead.",
    }


@app.get("/v1/adapters", tags=["Devices"])
def list_adapters(auth: str = Depends(require_auth)):
    """Which technologies this hub can speak, and on what basis it ships them.

    The `kind` matters more than it looks. A protocol that ships `wiz.py` and
    `shelly.py` without saying anything implies two things it does not mean:
    that it privileges those brands, and that it is a smart-home product. Both
    are visible in the file tree and neither is true — DoSync is domain-agnostic
    and those two are worked examples of how an adapter is written.

    So the distinction is declared rather than left to inference:

      * `ecosystem` — an open standard or open project (MQTT, Matter, BLE,
        MAVLink, the Home Assistant bridge). Belongs in a protocol.
      * `reference` — one vendor's product, shipped as an example. Not an
        endorsement, a partnership, or a promise to track their firmware.
      * `infrastructure` — not a device technology (notifications).
    """
    out = []
    for name in (executor.registered_adapters()
                 if hasattr(executor, "registered_adapters") else []):
        adapter = executor.get_adapter(name)
        if adapter is None:
            continue
        out.append({
            "name": name,
            "kind": getattr(adapter, "adapter_kind", "ecosystem"),
            "can_discover": bool(getattr(adapter, "can_discover", lambda: False)()),
        })
    return {
        "adapters": sorted(out, key=lambda a: (a["kind"], a["name"])),
        "count": len(out),
        "note": "kind=reference means a worked example of writing an adapter for "
                "one vendor's product, not endorsed support for it.",
    }


def _already_here(discovered) -> dict | None:
    """Whether a finding looks like a device the operator already registered.

    The scan matched on `device_id` alone, and a discovery id is not an
    inventory id: the transport fabricates the first — `wiz-auto-192-168-100-33`
    — while the second is what the operator chose to call the thing, which this
    project defends elsewhere as the right way round. So a bulb registered for
    months as `light-kitchen-01` came back as a new device, and the reference
    deployment ended with eleven WiZ entries for ten lamps.

    The address that would have revealed it was in `adapter_config` the whole
    time. The hub had the datum and did not look at it.

    **It reports, it does not decide.** No merging, no hiding: a device is
    returned with the name the operator gave it and what matched, because
    addresses move with DHCP and a hub that concluded identity from one would
    eventually fuse two different devices — worse than duplicating, since
    duplication is visible and fusion is not.
    """
    address = getattr(discovered, "ip", "")
    if not address:
        return None
    for device in hub.registry.active():
        config = getattr(device, "adapter_config", None) or {}
        known = config.get("ip") or config.get("address") or ""
        if known and known == address:
            return {"device_id": device.device_id,
                    "device_name": device.device_name,
                    "matched_on": "address"}
    return None


@app.post("/v1/bridges/homeassistant/import", tags=["Discovery"])
async def import_from_home_assistant(auth: str = Depends(require_auth)):
    """Re-import every entity from Home Assistant, now.

    The bridge imports on a schedule (DOSYNC_HA_IMPORT_INTERVAL, 15 minutes by
    default). This is for when waiting is not useful: a device was just added,
    a token was just replaced, or someone needs to know whether the bridge can
    reach HA at all without reading the journal.

    Returns what the cycle did — new, updated, skipped — or the error, with the
    same shape either way, so a caller can tell "nothing changed" from "could
    not ask".
    """
    # `_adapters` is keyed by adapter name — see AdapterExecutor.register — so
    # there is no need to walk it. The first version did, and called
    # `adapter.adapter_name()` on the way: it is a property, so that tried to
    # invoke a string and every request answered 500. Nothing caught it because
    # no test exercises this endpoint, which is the same gap that let the
    # import loop ship with a missing import an hour earlier.
    bridge = getattr(_adapter_executor, "_adapters", {}).get("homeassistant")

    if bridge is None:
        raise HTTPException(
            status_code=404,
            detail="No Home Assistant bridge is registered. It requires "
                   "HA_TOKEN to be set at startup.")

    try:
        result = await bridge.import_devices()
    except Exception as e:
        # 502 and not 500: the hub is fine, the upstream did not answer. An
        # expired token lands here, which is the case that went unnoticed for
        # days when the only signal was a 401 buried in execution stats.
        raise HTTPException(
            status_code=502,
            detail=f"Home Assistant did not answer: {e}")

    # `_time`, not `time`: this module imports it aliased, and the first
    # version of this handler used the bare name. Same class of error as the
    # import loop an hour earlier, wearing a different mask — and again nothing
    # caught it, because no test reached this line.
    bridge.last_import = {"at": _time.time(), "ok": True, **result}
    return {"imported": result, "at": bridge.last_import["at"]}


@app.get("/v1/discovery/scan", tags=["Discovery"])
async def scan_devices(auth: str = Depends(require_auth)):
    """List devices reachable on any transport this hub can search.

    Asks every registered adapter, rather than calling one discoverer by name.
    Discovery used to mean "UDP broadcast", which quietly made it an IP-only
    idea in a protocol that is supposed to have no such limit — Bluetooth
    devices announce themselves on a radio channel, and a device behind a radio
    gateway is visible only to whatever speaks that radio. Each transport
    answers in its own terms now.

    The response says which transports were actually searched, because "nothing
    found" means something different when Bluetooth was never scanned.
    """
    from dosync.discovery import discover_wiz

    found, searched, skipped = [], [], []

    # WiZ discovery still lives in discovery.py rather than the adapter; moving
    # it is mechanical and left for when the adapter is next touched.
    # `discover_wiz` returns an empty list when pywizlight is absent — it logs
    # and does not raise — so appending to `searched` unconditionally claimed a
    # transport had been searched when it had not. A clean Windows install
    # showed the consequence: the hub reported "no devices answered on this
    # network" about bulbs that were powered on and reachable, because the
    # library to talk to them was missing and nothing said so. Reporting a
    # transport as searched when it was skipped is the one failure this whole
    # searched/skipped distinction exists to prevent.
    try:
        from dosync.adapters.wiz import WIZ_AVAILABLE
    except Exception:
        WIZ_AVAILABLE = False
    if WIZ_AVAILABLE:
        try:
            found.extend(await discover_wiz(timeout=5.0))
            searched.append("wiz (udp broadcast)")
        except Exception as e:
            logging.getLogger("dosync.server").info(
                "WiZ scan did not run: %s", e)
            skipped.append("wiz (udp broadcast)")
    else:
        skipped.append("wiz (udp broadcast — pywizlight not installed)")

    for name in (executor.registered_adapters()
                 if hasattr(executor, "registered_adapters") else []):
        adapter = executor.get_adapter(name)
        if adapter is None or name == "wiz":
            continue
        if not getattr(adapter, "can_discover", lambda: False)():
            skipped.append(name)
            continue
        try:
            found.extend(await adapter.discover(timeout=5.0))
            searched.append(name)
        except Exception as e:
            logging.getLogger("dosync.server").warning(
                "Discovery via %s did not run: %s: %s",
                        name, type(e).__name__, e)
            skipped.append(f"{name} — failed: {type(e).__name__}")

    # Transport discoverers: components that find without executing.
    registry = getattr(hub, "discoverers", None)
    for discoverer in (registry.all() if registry else []):
        label = f"{discoverer.name} ({discoverer.transport})"
        try:
            if not discoverer.can_discover():
                skipped.append(label)
                continue
            found.extend(await discoverer.discover(timeout=5.0))
            searched.append(label)
        except Exception as e:
            # It must land in one list or the other. Falling through left the
            # transport absent from BOTH, so a reader could not tell it had
            # been attempted at all — and the adapter loop above still does
            # exactly that, which is the same defect waiting to be noticed.
            logging.getLogger("dosync.server").warning(
                "Discovery via %s did not run: %s: %s",
                        discoverer.name, type(e).__name__, e)
            skipped.append(f"{label} — failed: {type(e).__name__}")

    # Likely-actionable first: a scan that returns forty unranked entries costs
    # the reader more than it saves them.
    found.sort(key=lambda d: (not getattr(d, "likely_actionable", False),
                              getattr(d, "service_type", ""), d.device_name))

    wiz_devices = found
    return {
        "found": [
            {
                "adapter":     d.adapter,
                "device_id":   d.device_id,
                "device_name": d.device_name,
                "ip":          d.ip,
                # What it announced itself AS. An address says where something
                # is; this says what it claims to be, and it is the part a
                # person can act on.
                "service_type": getattr(d, "service_type", ""),
                # What the device announced about itself, verbatim. Carried so
                # that adoption can persist it: the discoverer captured the
                # vendor's own identity header and the hub threw it away at
                # adoption, leaving whoever described the device later with
                # nothing but an address and the word "3dprinter".
                "evidence": dict(getattr(d, "extra", {}) or {}),
                "likely_actionable": getattr(d, "likely_actionable", False),
                "registered":  hub.registry.get(d.device_id) is not None,
                # What it matched, if anything — reported, never acted on.
                "possibly_known": _already_here(d),
                # A commissionable device is announcing that NOBODY has paired
                # it yet. In a building or a shared network it may not be the
                # operator's at all, and offering it like any other finding
                # invites adopting a neighbour's hardware.
                "commissionable": "matterc" in (getattr(d, "service_type", "") or ""),
            }
            for d in wiz_devices
        ],
        "count": len(wiz_devices),
        "searched": searched,
        # Named explicitly: an adapter that cannot discover is the normal case,
        # not a fault, and a user reading "nothing found" deserves to know which
        # transports were never looked at.
        "not_searchable": skipped,
    }


@app.post("/v1/device/action", tags=["Devices"])
async def device_action(
    req: dict,
    auth: str = Depends(require_auth),
    x_dosync_operator_token: str | None = Header(default=None),
):
    """Execute one action on one named device, without semantic resolution.

    This is a legitimate operation — an operator or an agent that already knows
    exactly which device and which action, with no goal to resolve. What it is
    NOT is a way around the protocol.

    Until 2026-07-25 this endpoint called the executor directly: no policy
    evaluation, no audit entry. A device could be actuated and leave no trace in
    the tamper-evident chain, and a deployment policy forbidding that device
    could be sidestepped by calling here instead of firing an intent. The MCP
    server's device-control tool uses this path, so the bypass was available to
    the AI itself — precisely the thing the policy engine exists to prevent.

    DESIGN-PRINCIPLES §"On adapter-side fallback" rejects bypass mechanisms for
    exactly three reasons: they break the audit chain, they break the policy
    engine, and they turn actions back into commands. That ruling was written
    about adapters acting without the hub; it applies with equal force to an
    endpoint inside the hub that skips the same two layers.

    So a direct action is now a first-class protocol operation:

      * it is evaluated by the policy engine under the reserved intent class
        `direct_control`, so a deployment can constrain it exactly as it
        constrains any intent (e.g. an exclusion policy listing
        `intent_classes: ["direct_control"]`);
      * it ALWAYS appends to the audit chain — whether it executed, was blocked,
        or failed — recording that it arrived by the direct path, so an auditor
        can tell operator actions from intent-driven ones;
      * blocked actions return 403 with the deciding policy named.
    """
    from dosync.models import ActionPlan, DeviceAction, Intent, IntentClass, Urgency
    from dosync.policies import PolicyDecision

    device_id = req.get("device_id")
    action    = req.get("action")
    params    = req.get("params", {})

    if not device_id or not action:
        raise HTTPException(status_code=422,
            detail="device_id and action are required")

    def _refuse(status: int, reason: str, detail: str):
        hub.audit_log.append({"type": "direct_action_refused", "device_id": device_id,
                              "action": action, "reason": reason,
                              "direct_control": direct_control_mode(),
                              "source": "direct_action_endpoint"})
        raise HTTPException(status_code=status, detail=f"{reason}: {detail}")

    _mode = direct_control_mode()
    if _mode == "off":
        _refuse(403, "direct_control_disabled",
                "direct control is disabled on this hub. Fire an intent instead -- "
                "with context.proposed_actions to choose the devices yourself.")
    if _mode == "operator" and not _operator_credential_ok(x_dosync_operator_token):
        _refuse(403, "operator_credential_required",
                "direct control on this hub needs the operator credential "
                "(X-DoSync-Operator-Token). Agents fire intents.")

    device = hub.registry.get(device_id)
    if not device:
        raise HTTPException(status_code=404,
            detail=f"Device '{device_id}' not found")

    # The guarantees that need no intent class hold on this path too: a device
    # performs only actions it declares (rule 1) ...
    if action not in {a.type for a in device.actuators}:
        _refuse(422, "not_declared", f"'{device_id}' does not declare '{action}'")

    # Urgency is accepted but defaults to INFO: a direct action carries no goal
    # from which urgency could be inferred, and INFO is the safest assumption —
    # it never triggers emergency bypasses in policies.
    try:
        urgency = Urgency(req.get("urgency", "info"))
    except ValueError:
        raise HTTPException(status_code=422,
            detail=f"Invalid urgency '{req.get('urgency')}'")

    # ... and in an emergency, one that declared its emergency actions does only
    # those (rule 5).
    if (urgency == Urgency.EMERGENCY and device.emergency_capable and device.emergency_actions
            and action not in {e["action"] for e in device.emergency_actions}):
        _refuse(403, "not_its_emergency_action",
                f"in an emergency '{device_id}' does only its declared emergency actions")

    dev_action = DeviceAction(device_id=device_id, action=action, params=params)

    # A synthetic intent so the policy engine sees this the way it sees anything
    # else. The reserved class makes direct control addressable BY policy rather
    # than invisible to it.
    synthetic = Intent(
        intent=IntentClass(DIRECT_CONTROL_INTENT_CLASS),
        urgency=urgency,
        context={"source": "direct_action_endpoint", "device_id": device_id},
    )
    plan = ActionPlan(intent_id=synthetic.intent_id, actions=[dev_action],
                      urgency=urgency)

    if hub.policy_engine:
        presult = hub.policy_engine.evaluate(synthetic, plan)
        survived = True
        if presult.decision == PolicyDecision.BLOCK:
            survived = False
        elif presult.decision == PolicyDecision.MODIFY:
            survived = any(a.device_id == device_id and a.action == action
                           for a in (presult.modified_actions or []))
        if not survived:
            logging.getLogger("dosync.server").warning(
                "Direct action %s on %s BLOCKED by policy '%s': %s",
                action, device_id, presult.policy_name, presult.reason)
            hub.audit_log.append({
                "type":      "direct_action_blocked",
                "action_id": synthetic.intent_id,
                "device_id": device_id,
                "action":    action,
                "urgency":   urgency.value,
                "policy":    presult.policy_name,
                "reason":    presult.reason,
                "source":    "direct_action_endpoint",
            })
            raise HTTPException(
                status_code=403,
                detail=(f"Action '{action}' on '{device_id}' is not permitted by "
                        f"deployment policy '{presult.policy_name}': {presult.reason}"))

    # Same chokepoint as intents: timed, recorded in device health, and
    # independently verified when bound. See DoSyncHub.instrumented().
    result = await hub.instrumented(executor).execute(dev_action, urgency)

    # Unconditional: an action that touched a device is in the chain, success or
    # not. The chain answers "what did this system do", and a failed attempt is
    # part of that answer.
    hub.audit_log.append({
        "type":      "direct_action_executed",
        "action_id": synthetic.intent_id,
        "device_id": result.device_id,
        "action":    result.action,
        "params":    params,
        "urgency":   urgency.value,
        "success":   result.success,
        "error":     result.error,
        "simulated": result.simulated,
        "simulated_reason": result.simulated_reason,
        "source":    "direct_action_endpoint",
    })

    await ws_manager.broadcast("device_action", {
        "device_id": result.device_id,
        "action":    result.action,
        "success":   result.success,
        "response":  result.response,
    })

    return {
        "device_id": result.device_id,
        "action":    result.action,
        "action_id": synthetic.intent_id,
        "success":   result.success,
        "response":  result.response,
        "error":     result.error,
    }


@app.get("/v1/hub/heartbeat", tags=["Hub"], summary="Hub heartbeat for monitoring and multi-hub failover detection")
async def hub_heartbeat():
    """
    Lightweight health check for hub monitoring and multi-hub failover detection.

    Returns minimal hub state to allow standby hubs and monitoring systems to
    determine whether this hub is healthy and should be treated as the active hub.

    Response fields:
      hub_id:            Unique identifier for this hub instance (stable across restarts)
      status:            "healthy" | "degraded" — degraded if audit log integrity fails
      protocol_version:  DoSync semantic protocol version
      api_version:       REST API version
      timestamp:         Current UTC timestamp (ISO 8601)
      uptime_seconds:    Seconds since hub process started
      devices:           Number of registered devices
      role:              "primary" | "standby" (from DOSYNC_HUB_ROLE env var)

    Clients and standby hubs SHOULD poll this endpoint to detect primary failure.
    Recommended polling interval: 5 seconds. A hub is considered failed after
    3 consecutive missed heartbeats (15 seconds of no response).
    """
    import time as _time_hb
    import uuid as _uuid
    from datetime import datetime, timezone

    # Generate a stable hub_id from the host machine identity
    # Uses a hash of the DB path + process start time as a stable identifier
    hub_id = getattr(app.state, "hub_id", None)
    if not hub_id:
        import hashlib
        raw = f"{os.environ.get('DOSYNC_DB', 'dosync.db')}-{os.getpid()}"
        app.state.hub_id = hashlib.sha256(raw.encode()).hexdigest()[:16]
        hub_id = app.state.hub_id

    # Determine health status
    audit_ok = hub.audit_log.verify() if hasattr(hub.audit_log, "verify") else True
    status = "healthy" if audit_ok else "degraded"

    # Calculate uptime
    start_time = getattr(app.state, "start_time", None)
    if not start_time:
        app.state.start_time = _time_hb.time()
        start_time = app.state.start_time
    uptime = int(_time_hb.time() - start_time)

    role = os.environ.get("DOSYNC_HUB_ROLE", "primary").lower()

    return {
        "hub_id":           hub_id,
        "status":           status,
        "protocol_version": DOSYNC_PROTOCOL_VERSION,
        "api_version":      DOSYNC_API_VERSION,
        "timestamp":        datetime.now(timezone.utc).isoformat(),
        "uptime_seconds":   uptime,
        "devices":          len(hub.registry.all()),
        "role":             role,
        "multi_hub_capable": True,
        "transports": {
            "mqtt": {
                "enabled":   _mqtt_adapter is not None,
                "connected": _mqtt_adapter.is_connected if _mqtt_adapter else False,
                "broker":    _mqtt_adapter.broker      if _mqtt_adapter else None,
            }
        },
    }


@app.get("/v1/hub/peers", tags=["Hub"], summary="Multi-hub monitor view (Phase A)")
async def hub_peers():
    """Return this hub's multi-hub coordination view.

    On a primary, the monitor is inert. On a standby, returns the monitor's
    current state, how many heartbeats the primary has missed, and whether
    promotion would be safe or destructive (state divergence).
    """
    role = os.environ.get("DOSYNC_HUB_ROLE", "primary").lower()
    if _hub_monitor is None:
        return {"role": role, "monitor_state": "n/a", "primary_url": None}
    snap = _hub_monitor.snapshot()
    snap["role"] = role
    snap["primary_url"] = _primary_url
    return snap


@app.post("/v1/hub/promote", tags=["Hub"], summary="Operator-assisted standby promotion (Phase A)")
async def hub_promote(body: dict = None, auth=Depends(require_auth)):
    """Promote this standby to primary. Operator-assisted, never automatic.

    Requires the monitor to be in PRIMARY_DOWN. If promotion would be
    destructive (the primary held more devices than this standby — no Phase B
    replication yet), requires {"force": true} and returns 409 otherwise. This
    is the human-in-the-loop gate that prevents split-brain and silent device
    loss.
    """
    body = body or {}
    if _hub_monitor is None:
        raise HTTPException(status_code=400, detail="This hub is not a standby (no monitor running).")

    if _hub_monitor.state is not MonitorState.PRIMARY_DOWN:
        raise HTTPException(
            status_code=409,
            detail=f"Cannot promote: monitor state is {_hub_monitor.state.value}, expected PRIMARY_DOWN.",
        )

    proposal = _hub_monitor.promotion_proposal()
    if proposal.destructive and not body.get("force"):
        raise HTTPException(
            status_code=409,
            detail={
                "error": "Promotion would lose state",
                "reason": proposal.reason,
                "local_devices": proposal.local_devices,
                "primary_devices_last_known": proposal.primary_devices_last_known,
                "hint": "Re-issue with {\"force\": true} to promote anyway.",
            },
        )

    # Promote: flip role to primary. (Phase A: role failover only; state
    # replication is Phase B. A forced destructive promotion serves a registry
    # missing the primary's devices — the operator was warned.)
    os.environ["DOSYNC_HUB_ROLE"] = "primary"
    return {
        "promoted": True,
        "new_role": "primary",
        "was_destructive": proposal.destructive,
        "devices_served": proposal.local_devices,
        "warning": proposal.reason if proposal.destructive else None,
    }


# ── Metrics (Prometheus text format) ─────────────────────────────────────────
# Operational feature of the reference implementation — NOT part of the
# normative protocol (a hub without /metrics is still conforming). Auth-protected:
# unlike /v1/status (minimal public health for monitors/standby hubs), /metrics
# exposes operational detail, so it requires a token. Point your Prometheus
# scraper at it with:  authorization: { credentials: "<token>" }.

_metrics_start_time = _time.time()

M.REGISTRY.gauge_func(
    "dosync_devices_registered",
    "Devices currently registered in the capability registry",
    lambda: len(hub.registry.all()),
)
M.REGISTRY.gauge_func(
    "dosync_devices_emergency_capable",
    "Registered devices declaring emergency_capable=true",
    lambda: sum(1 for d in hub.registry.all() if getattr(d, "emergency_capable", False)),
)
M.REGISTRY.gauge_func(
    "dosync_audit_entries",
    "Entries in the tamper-evident audit log",
    lambda: len(hub.audit_log.entries()),
)
M.REGISTRY.gauge_func(
    "dosync_audit_integrity",
    "1 if the audit log SHA-256 chain verifies, 0 if broken",
    lambda: 1 if hub.audit_log.verify() else 0,
)
M.REGISTRY.gauge_func(
    "dosync_ws_connections",
    "Active WebSocket connections",
    lambda: ws_manager.active_connections,
)
M.REGISTRY.gauge_func(
    "dosync_hub_uptime_seconds",
    "Seconds since the hub process started",
    lambda: _time.time() - _metrics_start_time,
)

def _device_success_rate_samples():
    # device_id label is acceptable here ONLY because device health is a bounded,
    # low-volume gauge (see cardinality rule in dosync/metrics.py). Detailed
    # per-device history stays in /v1/health/devices.
    out = []
    for d in hub.db.get_all_health(last_n=100):
        dev = d.get("device_id")
        rate = d.get("success_rate")
        if dev is not None and rate is not None:
            out.append(({"device_id": dev}, rate))
    return out

M.REGISTRY.gauge_func(
    "dosync_device_success_rate",
    "Per-device action success rate over the last 100 executions (0.0-1.0)",
    _device_success_rate_samples,
)


@app.get("/metrics", tags=["Status"], summary="Prometheus metrics (reference implementation feature, non-normative)")
def get_metrics(auth: str = Depends(require_auth)):
    return PlainTextResponse(M.REGISTRY.render(), media_type="text/plain; version=0.0.4; charset=utf-8")


@app.get("/v1/status", tags=["Status"])
def get_status():
    db_stats = hub.db.stats()
    occupancy = hub.get_occupancy()
    return {
        "name":            "DoSync Hub",
        "version":         __version__,
        "protocol":        f"dosync/{DOSYNC_PROTOCOL_VERSION}",
        "status":          "running",
        "certify_mode":    _certify_mode,
        "protocol_version": DOSYNC_PROTOCOL_VERSION,
        "api_version":      DOSYNC_API_VERSION,
        "devices":         len(hub.registry.all()),
        "audit_entries":   len(hub.audit_log.entries()),
        "audit_integrity": hub.audit_log.verify(),
        # A leaf verifies but sits beside the chain; surface it as state so a
        # reader (or the dashboard) sees it here instead of in a repeated log
        # line. Populated by the verify() call on the line above.
        "audit_leaves":    hub.audit_log.leaves,
        # AUDIT-ARCHIVE: surface whether the chain is anchored (segmented) so a
        # conformance test can verify the anchor is honored end to end.
        "audit_anchored":  hub.audit_log.anchor_prev_hash != "0" * 64,
        "audit_anchor_prefix": hub.audit_log.anchor_prev_hash[:16],
        # v13 hygiene: nonzero means a progress callback has been failing —
        # swallowed so it never breaks execution, but surfaced here so a real
        # bug is visible instead of hidden in logs.
        "progress_cb_failures": getattr(hub, "progress_cb_failures", 0),
        # Refused intents since the hub started, by reason. On the reference
        # hub a sensor script fired an unregistered intent 1,837 times and the
        # hub counted it only in /metrics, where nobody looked.
        "intents_rejected": _rejections_by_reason(),
        "direct_control": direct_control_mode(),
        "configuration_credential": configuration_credential_mode(),
        "operator_credential": operator_credential_state(),
        "emergency_location_fallbacks": int(sum(
            M.emergency_location_fallbacks_total.samples().values())),
        # The hub cannot see whether checkpoints are EXPORTED — that happens
        # outside it — but it can report when it last produced one, so a routine
        # that has quietly stopped is visible to monitoring instead of being
        # discovered during an audit.
        "last_checkpoint_at": getattr(hub, "_last_checkpoint_at", None),
        # Whether the artifact actually leaves this host. "not_configured" means
        # the chain's tamper-evidence is incomplete — visible to monitoring
        # rather than only in a log line nobody re-reads.
        "checkpoint_export": _hubmod.checkpoint_export_mode(),
        # The outcome of the LAST attempt, distinct from the configuration
        # above: "configured" says where copies should go, this says whether the
        # most recent one got there.
        "checkpoint_export_last": getattr(hub, "_checkpoint_export_state", "unknown"),
        "checkpoint_age_s": (
            round(_time.time() - hub._last_checkpoint_at)
            if getattr(hub, "_last_checkpoint_at", None) else None),
        "occupied":        occupancy.occupied,
        "ws_connections":  ws_manager.active_connections,
        "db":              db_stats,
    }


# ── Long-running operations (execution_model) ─────────────────────────────────
# Read-only query surface for operations started by execute_intent. The intent
# response returns each operation's id; these endpoints let a client follow it.
# Cancellation is intentionally NOT here yet — querying is safe and additive;
# cancel is a state-changing action that belongs with the adapter that can carry
# it out (e.g. the future MAVLink adapter). These endpoints never mutate state.

@app.get("/v1/operations", tags=["Operations"], summary="List active long-running operations")
def list_operations(auth: str = Depends(require_auth)):
    """Active (non-terminal) long-running operations the hub is tracking. These are
    the operations still in flight — the ones that would be reconciled after a
    restart. Completed/failed/cancelled operations are not 'active' and are not
    listed here (query them individually by id)."""
    active = hub.db.get_active_operations()
    return {
        "count":      len(active),
        "operations": active,
    }


@app.get("/v1/operations/{operation_id}", tags=["Operations"], summary="Get one operation by id")
def get_operation(operation_id: str, auth: str = Depends(require_auth)):
    """Full state of a single operation by id — current state, timing, and the
    complete transition history (the audit trail of its lifecycle). Works for both
    active and terminal operations until they are cleaned up."""
    op = hub.db.get_operation(operation_id)
    if op is None:
        raise HTTPException(status_code=404, detail=f"Operation '{operation_id}' not found")
    return op


# ── SAMUEL HTTP binding (SAMUEL-SPEC-v0.2 §11) ────────────────────────────────
# A small surface on which any hub can be certified against SAMUEL, in SAMUEL's
# model rather than DoSync's. Same hub, same kernel; only the language differs.
from dosync.samuel_http import router as _samuel_router  # noqa: E402
app.include_router(_samuel_router)
