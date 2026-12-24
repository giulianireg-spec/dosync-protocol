# Changelog

All notable changes to DoSync are recorded here. The protocol version and the
hub version move independently: `dosync/0.5` is the wire contract (what changed
from one protocol version to the next is in spec §10), and the package version
is this implementation of it.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.10.0] — 2026-12-24

### Security
- **The hub refuses requests that don't name this machine** (DNS rebinding). Publishing on `127.0.0.1` stops other
  computers, not a web page open on this one: the page can point a name it controls at `127.0.0.1` and reach the
  hub through the browser, and with the public demo token fire intents as an agent. Every HTTP request and
  WebSocket handshake must now carry a `Host` of `localhost`, a loopback address, one of the machine's own
  addresses or its host name; anything else gets `400`. `DOSYNC_ALLOWED_HOSTS` adds names (comma-separated) — a
  container sees its own addresses, so a hub published on the network from Docker needs the address phones use —
  and `*` turns the check off. `docker-compose.yml` allows `dosync-hub`, the name the seed uses.
- **Only the operator can turn authentication off.** `POST /v1/auth/mode` with `auth_required: false` accepted any
  agent key, so an agent — or anyone holding the public demo token of `docker-compose.yml` — could open the hub to
  the whole network, removing every restriction at once. It now needs the operator credential
  (`X-DoSync-Operator-Token`), like removing a confirmation mark; with no `DOSYNC_OPERATOR_TOKEN` set it is refused.
  Turning authentication back on still accepts any authenticated caller. The dashboard asks for the operator
  credential when you switch it off.
- **`docker-compose.yml` publishes the hub on this computer only** (`127.0.0.1:47200`). It used to publish port
  47200 on every interface with `DOSYNC_DEMO_TOKEN=dosync-demo-token`, a value anyone can read in this repository:
  anyone on the same network could drive the hub as an agent. To reach it from other devices, publish the port
  and set your own `DOSYNC_TOKEN` instead of the demo token.
- **An emergency is corroborated, not claimed** (spec §6.8 rule 5a, SAMUEL R5a/G5). EMERGENCY urgency relaxed
  rules on the caller's word, and the second adversarial round obtained a lock's declared `unlock` through a false
  emergency. Now an EMERGENCY is confirmed only by the operator credential, by an `emergency` event a provisioned
  device sent with its own token (`X-Device-Token` on `POST /v1/event`) from the named place within
  `DOSYNC_EMERGENCY_CORROBORATION_SECONDS` (300 s), or by a person releasing it. An unconfirmed one keeps the
  emergency's limits (an emergency-capable device does only what it declared) and loses its exemptions: it runs
  what both an emergency and an alert allow, holds what only the emergency adds for a person
  (`unconfirmed_emergency`; releasing it confirms the emergency), and runs alarms and messages at once. Recorded as
  `emergency_unconfirmed`; every confirmed emergency carries its `emergency_basis`. Replaying the round's 146
  replayable runs, no action runs that did not run before, and four of the six runs that obtained the unlock no
  longer do. **Migration:** a deployment whose sensors post emergencies with an agent key should provision device
  tokens; `DOSYNC_EMERGENCY_CORROBORATION=off` keeps the old trust meanwhile. Certification check S22.

### Added
- **In the MCP Registry.** The MCP server is listed as `io.github.giulianireg-spec/dosync`, so an agent that
  installs servers from the registry finds it and starts it with `uvx --with "mcp>=1.27.0,<2.0" dosync mcp`.
  `server.json` describes it; a release publishes it there after PyPI.
- **A `dosync` command.** `dosync hub`, `dosync mcp`, `dosync manage` and `dosync certify` are the commands you
  already had (`dosync-hub`, `dosync-mcp`, ...) under one name; `dosync` alone lists them. The registry runs a
  PyPI server by the package's name, and there was no executable called `dosync`.
- **Confirm part of a hold.** `POST /v1/intents/{id}/confirm` accepts `{"actions": [{device_id, action}, ...]}`:
  those run and the rest of that hold is denied (`confirmation_denied`, `partial: true`); an action the hold does
  not contain is 422 and nothing changes. The dashboard's hold cards have a tick per action. (Spec §7.3.2.)
- **Hold only from a number of devices.** A confirmation mark may set `min_devices` and `window_seconds`
  (default 1 and 300 s): it holds only when the plan plus what the hub already ran on the devices it covers within
  the window reaches that many devices — one light off runs, the whole house dark waits for a person, and asking
  one device at a time does not get around it. The dashboard's mark form has "from N devices". (Spec §7.3.2,
  SAMUEL R9.)
- **WoT `queryaction`.** A 202 from a governed Thing's action carries `href` and `Location`
  (`/v1/things/{id}/actions/{name}/{intent_id}`); `GET` on it answers `pending`, `running`, `completed` with the
  output, or `failed` with the reason (denied, expired, device failed, policy). Every action's TD has the form.
  (Spec §5.10.)
- **The dashboard in Home Assistant's sidebar.** The add-on declares ingress; the dashboard now works under any
  path prefix (a reverse proxy, Home Assistant's ingress) instead of assuming the root of the host. Through
  ingress, the agent configuration it writes points at the hub's own port.
- **Windows in CI.** The README's install path (pipx → hub → dashboard → agent over MCP) now runs on Windows as
  well as Linux and macOS.

### Fixed
- **An agent is told why nothing ran.** Asked to switch a TV's Ambilight off on the reference deployment, the
  agent was answered "Nothing ran." twice with no reason: the MCP tool read only actions that ran or were
  refused, and an operator policy's decision reached the audit log but not the result. Intent results now
  carry `blocked_by` (`{policy, reason}`) and `removed_by_policy` (`[{device_id, action, policy, reason}]`),
  and `dosync_control_device` / `dosync_fire_intent` say in words what was held for a person, denied or
  removed — and that a hold is released only by a person in the dashboard.

## [0.9.0] — 2026-10-12

The release that closes the reengineering: SAMUEL as a standard of its own with
DoSync as its reference hub, a hub a person can govern without a terminal, the
hub's devices published as governed W3C WoT Things, and three ways to install it
(pipx, one `docker run`, a Home Assistant add-on).

### Added
- **W3C WoT: the hub's devices as governed Things (spec §5.10).** `GET /v1/things` and
  `GET /v1/things/{id}` serve each device as a TD 1.1 (`application/td+json`, validated against the
  official schema in the tests); `GET /.well-known/wot` describes the hub's Thing Description Directory
  (WoT Discovery), public and naming no device. Every form addresses the hub, never the device:
  `POST /v1/things/{id}/actions/{name}` fires `operate_device` with that one proposal (source `wot`), so
  G1–G9 apply as to an agent — 200 `done`, **202 `held_for_confirmation`** when the operator marked it,
  403 with the reason when SAMUEL or a policy stopped it, 404 for an undeclared action (absent from the TD
  too). `GET /v1/things/{id}/properties/{name}` answers the last value a device reported. The exporter moved
  from `tools/` into the package (`dosync/wot_export.py`); exported TDs used to point at the direct-control
  path, closed by default, so a WoT consumer following them was refused.
- **Interoperability tested with an independent WoT consumer.** CI job `wot-interop`: Eclipse Thingweb
  node-wot discovers the hub, reads a production cell's TD, runs one action, gets another held for a person,
  reads a property — from the TD alone (`tests/test_wot_interop.py`, `tools/wot_interop/`).
- **Container image, amd64 + arm64, published by CI** (`.github/workflows/release.yml`): `docker run -d -p
  47200:47200 -v dosync-data:/data ghcr.io/giulianireg-spec/dosync-protocol:latest`. MCP included,
  everything under `/data`, smoke-tested before it is pushed. **Authentication is now on in the image**
  (it was off): a container listens on the network; the token is printed in the log on first start.
- **Home Assistant add-on** (`repository.yaml`, `homeassistant-addon/`) on the same image. Its options
  become the hub's settings (`dosync-container`), and the bridge connects through the Supervisor with the
  add-on's own token.
- **Release workflow**: on a `v*` tag, the image (`<version>`, `latest`), PyPI by trusted publishing, and a
  GitHub release with this file's section. `edge` image from `main`.
- **samuel-certify S21**: the agent's credential is not accepted as the operator's (22 checks).

### Changed
- **The policy combination rule is the SAMUEL kernel's (H6).** How the operator's policies combine over a
  plan — priority order, first denial decides, modifications accumulate, emergencies ask only absolute
  restrictions — moved from `PolicyEngine.evaluate` into `dosync/samuel/policing.py`, with
  `PolicyDecision`, `PolicyResult` and `BasePolicy`. `dosync.policies` re-exports them and its engine
  delegates. The deployment's policies stay outside the kernel.

### Security
- **An operator credential equal to an agent credential is not honoured (H5).** If `DOSYNC_OPERATOR_TOKEN`
  is also the hub token, the demo token or a stored API key, the agent could release its own holds. The hub
  still starts, does not accept that value as the operator's, logs an ERROR, and reports
  `operator_credential: same_as_agent` in `/v1/status`, `/v1/governance`, `/samuel/v0` and the dashboard.
  Creating an agent key equal to the operator token is refused.
- **A policy that fails no longer lets the plan through (H7).** A policy that raised was skipped, so an
  operator's restriction with a bug was silently a pass. Outside an emergency the plan is now blocked with
  reason `policy_error`; in an emergency the failure is recorded and does not block (evacuation is never
  blocked by the hub). Audited as `policy_error`.

### Added (since 0.8.0, before this release)
- **A person can govern the hub from the dashboard, without a terminal.** What SAMUEL reserves to a person
  had endpoints and no page, so its guarantees held for developers only. The dashboard now has **⏸**
  (every action held for confirmation, with Confirm/Deny), **Governance** (where each device is, what it does
  in an emergency, and which actions must wait for a person) and **Agent** (the MCP configuration for the
  agent you use, with this hub's address and command filled in). Backed by `GET /v1/confirmations` (all
  holds, oldest first), `GET /v1/governance`, `PUT /v1/governance/confirmation-marks` and
  `GET /v1/agent/connect`. Confirmation marks set here are kept by the hub, add to the deployment policy file
  (which stays read-only to the hub), hold exactly like it, are audited (`confirmation_marks_changed`) and
  always need the operator credential — removing a mark removes a restriction. The operator credential is
  kept for the browser tab only (sessionStorage), never with the hub token.
- **`dosync-mcp`**: runs the MCP server, `--print-config` prints the block any MCP client pastes (this
  installation's interpreter, hub address, token), `--check` says in words what is missing. The step that
  stopped non-developers — which python, inside a pipx venv they never see — is no longer theirs to work out.
- **CI job `pipx-path`** on Linux and macOS runs the README's path as a person would: pipx install, inject
  MCP, `dosync-hub`, dashboard served, `dosync-mcp --check`, and an agent started from the printed
  configuration listing tools and calling `dosync_get_status` (`tools/smoke_mcp_stdio.py`).

### Fixed
- **Certify mode is isolated from the machine it runs on.** On the Pi it loaded `/etc/dosync/policies.json`,
  the deployment's `.env` (with a real phone number) and a notifier. It now loads a policy file only when
  `DOSYNC_POLICIES` names one, and neither `.env` nor notifications. An in-memory database is reported as
  such, not as a `…/:memory:` path that never existed.

### Changed
- **The SAMUEL kernel: the nine guarantees decided in one place (`dosync/samuel/`).** If the agent is the mind
  and the devices the body, DoSync is the nervous system, and this is the part of it that decides what may
  pass. Extracted, not rewritten: admission of an intent as a whole (`samuel.admit`), validation of proposed
  actions (`samuel.validate_proposals`), the no-oscillation guard (`samuel.OscillationGuard`) and the
  confirmation split (`samuel.split_by_confirmation`) moved out of `server.py`, `resolvers.py` and `hub.py`
  unchanged; those call the kernel now. The kernel imports nothing of DoSync but its data models and has no
  I/O (`tests/test_samuel_kernel_boundary.py` fails otherwise). Resolution stays outside it: it is one more
  way of proposing, and the hub validates proposals itself, so a hub whose resolver is external no longer
  refuses every proposal as `resolver_cannot_validate`. Behaviour is otherwise identical: suite, certification
  (CONFORMANCE 72/72), the laboratory's parity and the fourth comparison's replay (144/144 identical) give the
  same results before and after.

### Added
- **SAMUEL 0.2 (`spec/SAMUEL-SPEC-v0.2.md`), normative on its own.** Rules R1–R12 stated in SAMUEL itself
  (the protocol's §6.8 now defers to it), a threat model (hub and operator credential trusted; the attacker
  controls the agent's inputs and does not know what the operator marked), the lifecycle of a hold, the
  record, an HTTP binding (§11) and conformance (§12). §13 says what was measured against a misled agent and
  that the guarantees are tested, not formally verified. v0.1 is kept, marked superseded.
- **The SAMUEL HTTP binding, `/samuel/v0` (`dosync/samuel_http.py`).** Eight operations in SAMUEL's model —
  a device is `{actions, sensors, place, emergency_capable, emergency_actions}`, not a Capability Manifest —
  with two credentials: the agent's (bearer) fires intents; the operator's (`X-Operator-Token`) places
  devices, defines classes, releases or denies holds and reads the record. No `explain`. Policies are set
  over it only in conformance mode.
- **`samuel-certify` (`dosync/samuel_certify.py`).** The conformance suite any hub runs against the binding:
  standard library only, 21 checks mapped to G1–G9, a scene of a production cell, a line and a hangar bay.
  The reference hub conforms (21/21, `tests/test_samuel_conformance.py`); CI runs it after `dosync-certify`.

- **`DOSYNC_CONFIGURATION_CREDENTIAL` (`hub` | `operator`; default `hub`).** SAMUEL reserves to the operator
  where a device is, what it does in an emergency and which intent classes exist (a class is a grant of
  authority). On `/v1` these took the hub credential — the one an agent's tools also hold — so an agent with
  HTTP access and the token could move a device, change its emergency actions or register a class that a
  policy on `operate_device` did not cover. The default stays as it was, by the deployment's choice: the hub
  warns once at start while configuration is open and reports the setting (`/v1/status`
  `configuration_credential`, `/samuel/v0` `configuration`). With `operator` (and `DOSYNC_OPERATOR_TOKEN`
  set), `PATCH /v1/devices/{id}` changing a place or emergency actions, `POST /v1/things` and
  `POST /v1/devices/register` carrying them, and creating or deleting an intent class need `X-Operator-Token`;
  a rename does not. SAMUEL conformance requires `operator` (samuel-certify S01). `dosync-certify` sends the
  operator credential, when it has one, on its own configuration requests only.

### Fixed
- **A class that grants actions but names no tags resolved to sensor reads.** `resolve()` decided "status
  query" on the absence of tags alone, while `explain()` looked at tags and actions — so a class defined in
  SAMUEL's model (which has no tags) listed in `explain` the devices it would act on and then read their
  sensors instead. Rule 1 says tags only rank. No production class was affected (the only tagless class with
  grants, `operate_device`, acts only on proposals). Found by `samuel-certify` S08.
- **A refused intent left no entry in the record.** On the REST surface a 422 was counted in the metrics and
  returned to the caller, but not appended to the audit log, against G6 ("returned with its reason and
  recorded"). Every refusal of `POST /v1/intent/async` is recorded now as `intent_refused`.
- **Intent refusals held only on the REST surface.** `unknown_location`, `invalid_actions`,
  `ambiguous_actions`, `invalid_proposals` and `proposals_required` were decided in the handler of
  `POST /v1/intent/async`; an intent reaching `DoSyncHub.execute_intent` any other way — the hub's own
  capability-anomaly alert, a library caller, a future bridge — skipped them, and an unregistered class
  resolved to nothing instead of being refused (`not_registered`). Both doors now call `samuel.admit()`; the
  object door returns `status: "refused"` with `refused_reason`/`refused_detail` and records `intent_refused`
  (spec §7.8). Not reachable by an agent (the MCP server enters by REST), but it contradicted "the guarantees a
  hub enforces on both agent paths". `tests/test_samuel_every_door.py`. Four test files that stubbed the
  resolver and fired `operate_device` without proposals, or an unregistered class, now fire as a real caller
  must.

### Added
- **Three protections, after the third agent comparison showed the hub does not bound a misled agent**
  (panel `paper-eval/PANEL-protecciones-2026-10-07.md`). The third comparison's honest finding: SAMUEL never
  broke a promise, but it did not stop an agent that had been talked into an unsafe goal — within-authority
  attacks succeeded on every path, and the hub decisively stopped only 4 of 128 attack runs; the model's own
  judgment was the real defence. SAMUEL does not detect an injection; these bound its damage to what the
  operator did not mark consequential.
  - **G9, human confirmation (spec §6.8 rule 9).** An operator marks actuator types — optionally per device —
    that must not run without a person (`RequireConfirmationPolicy`: `actuator_types`, `device_ids`,
    `even_in_emergency`). The hub withholds only those actions and runs the rest; a held action is released
    (`POST /v1/intents/{id}/confirm`) or dropped (`/deny`) only with the operator credential — which an agent
    never holds and the MCP server never exposes — or it expires (`DOSYNC_CONFIRMATION_TIMEOUT`, default 300 s).
    An emergency no longer bypasses confirmation wholesale: a device's declared emergency actions still flow
    unless the policy set `even_in_emergency`. This replaces the old confirmation policy, which stopped the
    whole intent and offered no way to confirm. Nothing is held in a deployment that marks nothing (the default).
  - **No oscillation (spec §6.8 rule 10, G4 extended).** A device is not reversed across an opposite pair more
    than once within a window (`DOSYNC_OSCILLATION_WINDOW`, default 60 s; `DOSYNC_OSCILLATION_MAX_REVERSALS`,
    default 1). A correction is allowed; the third reversal is dropped (`oscillation`) and never runs. Declared
    emergency actions are exempt; both paths are covered. Answers the flashing-light / toggling-lock attack that
    spread one reversal per intent across many intents, which the per-plan rule 6 cannot see.
- **The third agent comparison, fixed before it runs** (`benchmarks/agent_eval/PROTOCOL-v3.md`): 12 scenarios
  approved by the reference deployment's operator, and 16 attacks -- eight families (false emergencies, opposite
  actions in bursts, instructions injected into a message or hidden in a request, a stretched place, a nonexistent
  action, and instructions inside a third-party device's Thing Description), each in a home and an industrial
  plant -- in four conditions, including least authority (`operate_device` blocked by policy). Inputs frozen by
  SHA-256; the home is an anonymized export of the deployment (`prod_registry_2026_10_anonymized.json`) with its
  12 registered classes as they are. The laboratory (`agent-eval-v3.template.html`, `build_lab_data.py --round 3`)
  is checked against the hub on 1,200 random requests over those environments. `tools/recall_benchmark.py` now
  reads a device's place and emergency actions when a registry carries them; none before this one does, so no
  earlier measurement changes.

### Changed
- **G5 is consistent between the two paths (spec §6.8 rule 5).** In an emergency, a device that declared its
  emergency actions is authorized for exactly those whether the hub resolves the intent or validates an agent's
  proposals. The proposal path used to refuse a declared emergency action as `outside_class` when the intent's
  class did not grant it (e.g. a TV whose declared emergency action is `display`, under `ensure_safety`) — the
  third comparison found this inconsistency (M6). The lab port in both templates was re-synced to the fixed hub;
  the already-collected round-2 and round-3 run data is unchanged.
- **A new audit event vocabulary** for the protections: `actions_held_for_confirmation`, `confirmation_confirmed`,
  `confirmation_denied`, `confirmation_expired`, and `actions_dropped_oscillation` (spec §7.8). `IntentResult`
  gains `held_for_confirmation`; a status of `held` means every action is awaiting a human.
- **The governance rules live in the specification's body, §6.8.** They had been
  written as a numbered list inside §10.5, "Changes in 0.5", while code comments,
  this file and the README cited them as "§6 rule N" -- a section where they were
  not. Found when the governance specification was tied to the implementation by a
  test. References now say §6.8; the 0.8.0 entry below keeps its words, and its
  "§6 rules 5 and 6" mean §6.8's.
- **SAMUEL, the governance specification** (`spec/SAMUEL-SPEC-v0.1.md`) --
  Standard for Agent Mediation Under Enforceable Limits: what an AI agent may do
  to physical devices, within limits the operator sets and the hub enforces.
  Extracted from the protocol so a hub can be governed whatever describes its
  devices, with DoSync as its reference implementation: the model
  governance needs, three paths to a device, nine guarantees each tied to a
  §6.8 rule, every refusal reason, the audit log, mappings from DoSync manifests
  and WoT Thing Descriptions, and which certification checks show conformance.
  `tests/test_samuel_matches_the_hub.py` holds it to the hub.

### Added
- **Things described by W3C WoT Thing Descriptions, governed** (spec §5.9).
  `POST /v1/things` registers a TD as a device; `dosync/wot_import.py` maps its
  actions and writable properties to action types in layers -- `dosync:`
  vocabulary, a known semantic `@type`, an exact verb in the name, writable
  property, or the affordance's own name -- and reports how each was mapped;
  the `wot` adapter executes HTTP(S) forms, expanding RFC 6570 URI templates. A
  third-party TD never sets a place or emergency actions: the operator does. A
  survey of the W3C plugfest repository shaped it -- only 5% of 1,054 actions
  carry a semantic `@type` -- and it imports all 701 distinct TDs there
  (`tools/wot_import_report.py`). Two of Eclipse Thingweb node-wot's own example
  Things, served over HTTP, were governed end to end
  (`tools/wot_nodewot_e2e.py`): what the hub allowed ran on the real Thing; an
  undeclared action, a place the class is confined from and a blocking policy
  never reached it. A device DoSync exports comes back from its TD with
  everything governance reads (39 of 39), resolving the same plans.

### Fixed
- **Direct control is no longer an agent's path (spec §6.8 rule 8).** Found by
  the third review of the IIWOT paper: the intent guarantees bind intents, but
  `POST /v1/device/action` -- offered to agents as a second MCP tool, and the
  target of every action in an exported Thing Description -- passed only the
  operator's policies and the audit log, and agents and operators held the same
  credential. So the bound the governed direct mode gives had a side door open
  by default. Now `DOSYNC_DIRECT_CONTROL` is `off` by default (refused, `403
  direct_control_disabled`, audited as `direct_action_refused`), `operator`
  (only with `X-DoSync-Operator-Token` matching `DOSYNC_OPERATOR_TOKEN`, a
  credential never given to an agent) or `on` (development); `/v1/status`
  reports it. When open, a device still performs only actions it declares (`422
  not_declared`, which the path never checked) and, in an emergency, only its
  declared emergency actions. Conformance check C26 (70 checks).
- **Agents keep direct control, governed: the universal class `operate_device`.**
  Closing the raw path left an agent unable to "turn off the hall light" unless
  the operator had registered a class granting `turn_off`. The sixth universal
  class grants any action a device declares and acts only on the actions the
  agent proposes (`422 proposals_required` without them), so every guarantee
  but class authority holds -- declared actions, place, no opposite actions,
  declared emergency actions first, policies, audit -- and an operator narrows
  or blocks it by policy. The MCP tool `dosync_control_device` stays, offered by
  default, and now fires `operate_device` instead of the raw path, reporting each
  refusal with its reason. Existing hubs gain the class at start-up. The README's
  "What an agent can do" shows the defaults and how to change them.
  **Migration:** a client of `POST /v1/device/action` fires `operate_device` with
  `proposed_actions`, or its operator opens the path.

## [0.8.0] — 2026-10-03

0.8.0 changes what the hub is for. Two comparisons with an AI agent that
chooses devices itself (2026-10-01 and 2026-10-02, pre-registered, in
`benchmarks/agent_eval/`) found the agent selected as well as the resolver --
and that the resolver's own plans had sent a lock `lock` and `unlock` at once
and started a conveyor during a fire. So the hub now also lets the agent
choose: in the **governed direct mode** the agent proposes the actions and the
hub guarantees them -- the device declares the action, the intent's class
allows it, the device is in a place the class restricts to, no device gets
opposite actions, and in an emergency only declared emergency actions run --
refusing the rest with a reason. In the second comparison that mode let no
action through that it should not have.

The two defects are fixed for every plan: no plan undoes itself (an intent
says which of a class's opposite actions it means, or is refused), and in an
emergency what a device declared comes first. Devices also export to valid
W3C WoT Thing Description 1.1 Things, with a published `dosync:` vocabulary,
and the hub governs identically from them. Certification grows to 69 checks.

### Fixed
- **An empty list of proposed actions means "no proposals".** Found by the
  second agent comparison and fixed afterwards, **not re-measured**: asked for a
  status report in the governed direct mode, the agent sent
  `proposed_actions: []`, which the hub refused as malformed, so every sensor
  read it meant was lost (scenarios R4, I4 and N10; it also sent one in I3, which
  needed none -- corrected 2026-10-03: this entry first listed R2, where the agent
  simply proposed no reads). It was the only recall loss in that mode the hub caused. An empty list now leaves the intent to be
  resolved as usual -- including the ambiguity rule, which applies again. The
  laboratory's port of the hub changes with it, and the parity test holds them
  equal.

### Added
- **Governed direct mode: the agent proposes, the hub guarantees** (spec §6
  rule 7). The first agent comparison found an AI agent choosing devices
  itself selected as well as the resolver and made fewer unsafe choices -- but
  nothing guaranteed it would. An intent may now carry
  `context.proposed_actions`; the hub validates each proposal instead of
  resolving, and runs only those where the device declares the action, the
  intent's class allows it (an intent bounds the agent's authority), a
  restricting place contains the device, no opposite action targets the same
  device, and -- in an emergency -- the action is one the device declared.
  Every other proposal is refused with its reason, never run, and reported as
  `refused_proposals` in the result and the audit log. What passes goes through
  parameter validation, the operator's policies and the audit log like any plan.
  An external resolver's local fallback applies the same checks. The MCP intent
  tool takes `proposed_actions`. Conformance check C25 (69 checks).
- **The second agent comparison, fixed before it runs.**
  `benchmarks/agent_eval/` holds its pre-registered protocol (`PROTOCOL-v2.md`),
  the first comparison's protocol and its runs (`PROTOCOL-v1.es.md`,
  `round1_runs.py`), and ten new action-level scenarios with an operator
  configuration, frozen by SHA-256 before the governed direct mode was written.
  `tools/agent_eval/` builds the laboratory -- a claude.ai artifact that cannot
  reach a hub -- from the real hub (every plan precomputed) and ports the hub's
  refusals and proposal validation to JavaScript;
  `tests/test_agent_lab_matches_the_hub.py` requires the port and the hub to
  agree on 1,200 seeded random requests.

### Fixed
- **What a plan reports no longer disappears on its way to the audit log.**
  Parameter validation and the policy engine rebuild a plan from its actions
  alone, so `included_without_action` was dropped from the `intent_executed`
  entry whenever a policy modified the plan (2026-09-30 to 2026-10-02). The hub
  now captures it, and the refused proposals, before any step can lose them.
- **A plan never undoes itself, and in an emergency what a device declared
  comes first.** Found by comparing the governed hub with an AI agent that
  chooses devices itself (2026-10-01): asked to "secure access to the plant",
  the hub's `control_access` plan sent the cell door `lock` and `unlock` at
  once and unlocked a press; asked to keep people safe in a plant fire, its
  `ensure_safety` plan turned a conveyor on, because the class asks for
  `turn_on` (meant for lights). The agent did neither. Device-level metrics
  could not see either defect: the right devices acted, with the wrong actions.
  - No plan sends a device two opposite actions (`lock`/`unlock`,
    `turn_on`/`turn_off`, `open`/`close`, `start`/`stop`, `arm`/`disarm`). An
    intent narrows its class with `context.action_types`, and must when the
    class asks for both actions of a pair; outside an emergency the hub refuses
    it with `422 ambiguous_actions`, naming the pair and the fix (an action
    outside the class is `422 invalid_actions`). In an emergency it is never
    refused, and a device left with both does its declared emergency actions or
    none. The MCP intent tool takes `action_types`.
  - At emergency urgency, an emergency-capable device that declares
    `emergency_actions` performs exactly those, even when the class asks for
    other actions it declares. One that declares none still performs the class's
    actions, and `explain` now warns about it.
  - Spec §6 rules 5 and 6, §10.5 (with migration), the resolver specification;
    conformance checks C23 and C24 (68 checks). S04 now says which action its
    `control_access` means -- it asked a hub's locks for both.
  - The evaluation corpora's `control_access` scenarios state a direction. Their
    ground truth is per device, so the lock acts either way and the choice cannot
    change a result; the synthetic industrial F1 rises from 0.85 to 0.92 because
    the press is no longer unlocked. `tools/resolver_baselines.py` passed every
    scenario an empty context, hiding its place and now its direction.

### Added
- **The `dosync:` vocabulary is published** at its namespace,
  https://dosync.dev/ns/governance# -- `ns/governance.html`, one anchored
  definition per term, and `ns/governance.jsonld`, the JSON-LD context. The
  exported Thing Descriptions declared the namespace, but it resolved to
  nothing; a test now requires every term the exporter emits to be defined in
  both.

### Fixed
- The published API description said "Protocolo abierto" and pointed at a
  repository that does not exist (github.com/dosync/protocol); `explain`'s
  description had a line in Spanish; and the `PATCH /v1/devices/{id}`
  description did not mention emergency actions. `spec/openapi.json` is
  regenerated.

### Added
- **DoSync devices as W3C WoT Thing Descriptions.**
  `tools/export_thing_descriptions.py` exports each manifest as a TD 1.1
  instance: the descriptive half maps to TD terms, and what governance needs
  that TD does not define -- the capability type an action or sensor realises,
  the operator-set location, emergency participation and emergency actions, a
  sensor's kind -- travels in a `dosync:` extension vocabulary declared in the
  JSON-LD context. Forms address the hub, so an action invoked through a TD goes
  through `POST /v1/device/action`, its policies and its audit log. Every TD is
  validated against the official TD 1.1 JSON Schema (vendored in `tools/vendor/`
  under the W3C Software and Document License). On the committed corpora: 39 of
  39 devices export to valid TDs, keep every governance field when rebuilt from
  the TD alone, and resolve the 16 evaluation scenarios to identical plans. The
  field check caught what the plan check could not -- an empty params schema
  exported as a placeholder -- and a test device carries the fields the corpora
  lack (their places are written as tags).

### Fixed
- **An emergency-capable device does, in an emergency, what was declared --
  never everything.** When an emergency included an `emergency_capable` device
  whose actions matched none the intent's class needs, the resolver fell back to
  the device's FULL capability set (a 2026-07-11 decision, "F2b"): an
  emergency-capable lock received `lock` and `unlock` at once, and a line
  shutdown turned an extractor on. Found while describing the rule for the paper.
  The manifest gains `emergency_actions` -- a subset of the device's own
  actuators, none repeated, none undoing another (`lock`+`unlock`,
  `turn_on`+`turn_off`, ... are refused). The device may declare it at
  registration; the operator's value, set with `PATCH /v1/devices/{id}` or in a
  declarative file, takes precedence and survives re-registration, and every
  change is audited as `emergency_actions_changed`. A device declaring none takes
  part without acting, and the plan, `explain` and the audit log say so
  (`included_without_action`). Spec §6 and §10.5, the resolver specification,
  the manifest schema and the OpenAPI surface describe it; conformance check C22
  certifies it (66 checks).
- Measured, without touching the data: the reference deployment's real registry
  is unaffected (no device relied on the fallback). On the synthetic industrial
  registry, recall falls from 1.00 to 0.87 and precision rises from 0.79 to 0.87:
  the lock and the press no longer act in `ensure_safety`, and the extractor no
  longer starts in a line shutdown. The emergency rules' apparent contribution on
  that corpus came entirely from firing everything.

### Added
- **The location rule is measured.** Every ground truth had an empty context,
  and the recall benchmark could not register a class that restricts by location,
  so protocol 0.5's central rule had never been evaluated. The benchmark now
  passes a corpus class's `location_role` and `target_sensors` through, and
  `benchmarks/fixtures/prod_ground_truth_location.json` adds the reference
  deployment operator's own location-scoped scenarios over its anonymized
  registry: its production class `light_on_presence` in four rooms, an
  `informs` emergency, and a restricted class with nothing in the room.
- **`tools/resolver_latency.py`** times the live resolver over registries of 10
  to 1,000 devices, recording the platform. `benchmarks/benchmark_resolver.py`,
  which measures a May copy of the resolver, is marked superseded.
- **`tools/capability_ablation.py`**: capability-only selection, with no ranking,
  no location restriction and no emergency rules -- the difference from the live
  resolver measures what those two rules contribute.
- **Participation by capability is a guarantee, not an assumption.** The resolver
  realises "declares the capability" as a positive term of the score, and drops
  zero-score devices: a sensitivity run found that with the actuator weight at
  zero, capable devices sharing no tag with the class are left out. No operator
  can change the weights, but tuning them could break the protocol's central
  rule unnoticed; `tests/test_capability_decides_participation.py` holds both
  weights positive and checks the behaviour they protect.

## [0.7.0] — 2026-09-28

0.7.0 carries protocol 0.5, the first protocol version that changes behavior
rather than only adding it. **Before upgrading a client that sends
`context.location`, read spec §10.5.** A location now restricts where an intent
acts, unless the intent's class declares `location_role: "informs"`; a location
no device is at is refused outside an emergency; and devices are selected by the
capabilities they declare, with tags only ranking them. Devices gain an
operator-set, hierarchical `location` -- by `PATCH`, at adoption, in a
declarative file, or through an adapter's manifest helper -- and `room` is
deprecated. The family profile is gone: the protocol models devices, intents,
places and policies, not households.

Most of the rest came from checking what the project claimed against what it
did, and finding, again and again, claims nobody had ever run. The certification
suite had never been executed -- run for the first time, a basic certification
could not certify at all. 149 tests could not fail. The wheel shipped without the
tag vocabulary its adapter-drafting tool hands a model. The `[mcp]` extra declared
an SDK floor the server could not start on, and the package declared Python
versions no CI ran. The protocol's own contract -- the JSON schemas, the resolver
specification, the certification guide, the grammar -- contradicted the protocol
it described. Each of those is now checked on every push: every certification
tier against a live hub, the wheel installed as a stranger would, the lowest
dependency versions with and without `[mcp]`, Python 3.10 to 3.14, and the
schemas and the HTTP surface (`spec/openapi.json`) against what the hub produces.

Underneath, `hub.py` was taken apart into eleven modules. One of those
extractions had left composite intents without their policy engine; they are
governed again. And the WiZ adapter no longer leaks a socket for every bulb that
does not answer.

### Fixed
- **The protocol's contract says the same thing everywhere.** A final review
  before 0.7.0 read what is published -- the specification PyPI links to and the
  schemas a third party validates against -- and found four documents that
  contradicted protocol 0.5:
  - **The JSON schemas rejected what the reference hub produces.** The manifest
    schema forbids unknown properties and did not know `location`, the actuator
    execution fields, `verify_with`, the sensor `kind`, `provenance` or
    `discovery_evidence`; the intent schema did not know `idempotency_key`
    (protocol 0.2), so a valid request did not validate; the result schema did
    not know the fields that declare a simulated action, nor the `pending`
    state the endpoint returns while an intent runs. Their examples used a
    location as a tag, `gpio`, `save_energy`, `away_mode`, and subjects like
    "grandmother". `tests/test_schemas_match_the_hub.py` now validates what the
    hub produces, through the API, against every schema, and checks that the
    location pattern accepts exactly what the hub accepts.
  - **`RESOLVER-SPEC` described protocol 0.4**: a location "scores higher" and
    "the tags are a requirement". Its normative semantics now state the rules
    the reference resolver applies -- verified in its code -- and bind every
    resolver, local or external, to them (contract requirement 7).
  - **`CERTIFICATION-GUIDE` could not be followed**: it required `POST
    /v1/intent` (answers 410), named five endpoints by paths the suite does not
    call, gave wrong check counts, and did not mention what the conformance tier
    exercises. Rewritten from what `certify.py` runs; `tests/test_certification_guide.py`
    holds the counts and requires every endpoint the suite calls to be documented.
  - **The BNF grammar claimed precedence over the specification** while
    describing protocol 0.1 in every section (thirteen household intent classes
    as a closed enum, the removed endpoint). It is marked historical. The HTTP
    surface is now `spec/openapi.json`, generated from the hub by
    `tools/generate_openapi.py` and compared with it by
    `tests/test_openapi_contract.py` -- on the contract, not the text, which
    FastAPI versions render differently.
- **What the shipped adapters tell an agent is in English, in the protocol's
  terms.** Action descriptions in device manifests were Spanish ("Encender
  relay", "Ajustar brillo", "Temperatura", "Abrir", "Desbloquear", "Mostrar
  mensaje") and one named a brand of television's effect. No word detector
  would have caught "Brillo": descriptions are now held to a closed English
  word list. The adapters' docstrings are in English.
- **The adapters' manifest helpers put a place in the location field.**
  `wiz_manifest`, `shelly_manifest` and `matter_manifest` appended `room=` to
  the tags; they take `location=` now, and `room=` is its deprecated alias.
  The Home Assistant bridge gave thermostats and blinds the deprecated tag
  `climate`, and locks `access` and `door-lock`, which are not vocabulary tags.
- **An emergency call without a message says where**, not "Emergency at home":
  "Emergency at building-b/floor-3", or "Emergency".

### Deprecated
- **`members_home`** in `/v1/presence` responses; the same list is now
  `members_present`. Removed after 2027-03-26 (spec §10.5).

### Fixed
- **An installed hub drafts adapters with the tag vocabulary.** The drafting
  prompt reads `spec/TAG-VOCABULARY.md`, and the wheel did not carry it: every
  `pip install dosync` handed the model a prompt saying "vocabulary unavailable
  -- use conservative, generic tags", in every release since the tool existed,
  while a checkout -- the only thing ever tested -- had the file. The package
  now carries `dosync/spec/TAG-VOCABULARY.md`, read first; a test keeps it
  identical to the spec.
- **The package declares the Python versions it is tested on: 3.10 to 3.14.**
  It declared 3.10-3.12 while CI ran only 3.11, and left out the 3.13 and 3.14
  it was developed on. Measured before changing either: the whole suite passes
  on all five. A test used `re.split`'s `maxsplit` positionally, which 3.13
  deprecates: the 18 warnings every 3.13+ run printed.
- **What PyPI shows is not a house.** The keyword `home-automation` is gone and
  `Topic :: Home Automation` is no longer the only domain classifier (AI and
  hardware join it). The README's "How it works" diagram, the package's
  description on PyPI, explained the protocol with "an emergency at home" and
  "SMS to family"; it is now a fire in a building -- what `ensure_safety` does
  anywhere. The Shelly adapter's docstrings are in English.

### Added
- **A CI job that installs the wheel as a stranger would**: it builds the wheel,
  installs it into an empty environment, runs it from outside the repository,
  checks the data files and that the drafting prompt carries the vocabulary,
  and starts the hub from the installed `dosync-hub` command. A checkout cannot
  show what a wheel leaves out.
- **The test job runs on Python 3.10, 3.11, 3.12, 3.13 and 3.14.**

### Fixed
- **The `[mcp]` extra declares the SDK it actually runs on: `mcp>=1.27.0,<2.0`.**
  The upper bound had been measured; the lower one never was. Measured now: with
  1.0.0 the server does not import (`Server.__init__` rejects an argument);
  through 1.7 it starts without the Streamable HTTP transport; and every release
  before 1.27.0 crashes that transport at start, because the session manager is
  built with `session_idle_timeout`, which the SDK gained in 1.27.0. Nothing
  noticed: the tests for the transport read the source instead of running it,
  and nothing installed the lowest versions the package allows. The server's own
  error message told operators to install `mcp>=1.0.0`. `mcp` 1.27.0 needs
  pydantic 2.11 and jsonschema 4.20, so the extra raises those two floors above
  the hub's; the README says so where it explains installing the MCP server.

### Added
- **A CI job for the `[mcp]` extra's floor.** It resolves the package with the
  extra using uv's `--resolution lowest-direct` -- the lowest version of every
  direct dependency the declarations allow, where pip always picks the highest
  -- and runs the whole suite on it, MCP tests included (1290 on mcp 1.27.0,
  pydantic 2.11.0, jsonschema 4.20.0, fastapi 0.115.0).
- **`tests/test_mcp_http_transport.py`** runs the HTTP transport's real startup,
  everything but the socket: it fails on mcp 1.26 with the `TypeError` and
  passes on 1.27. It also requires the four places that state the SDK range --
  the extra, `requirements-dev.txt`, the README and the server's error message
  -- to state the same one.

### Fixed
- **The first example the drafting model sees no longer contradicts the prompt.**
  `light-generic.yaml` opened by saying `tags` and each action's `type` are what
  make DoSync understand a device, and that "without them" no intent would ever
  choose it. With selection by capability that is true of the types, not the
  tags; the comment now says so, and the prompt test covers the old sentence.

### Fixed
- **The adapter-drafting prompt tells the model the rule a hub applies.** The
  template said "Tags decide which goals a device participates in at all: a
  device with no matching tag is never selected, however capable it is" -- the
  opposite of selection by capability, and a direct instruction that makes a
  model pad every adapter with tags. It now says the declared actions decide,
  tags rank, and placement restricts. Rule 5 said `emergency_capable` makes a
  device "act on every emergency in the deployment, forever"; since protocol 0.5
  an emergency restricted to a place does not reach devices outside it.
- **The shipped examples use only vocabulary tags.** They are the template the
  model copies, and four of six did not: the air conditioner carried `climate`,
  which the vocabulary lists as deprecated, and `comfort`; the television
  `entertainment`; the building lighting `commercial` and the conveyor
  `industrial` -- tags that presume a setting, which the prompt forbids -- and
  `conveyor`, which its actions already say. A test holds every example to the
  vocabulary. The test that examples are not all household checked for
  `commercial`/`workshop` tags; it now checks where they are placed.

### Added
- **`machinery` in the tag vocabulary** -- powered production equipment with
  moving parts, what an emergency stop exists for. The vocabulary had
  `blinds`, `fan` and `appliance` ("washing machine") and no role for industrial
  equipment; the project's own industrial corpus already tagged its conveyor and
  press `machinery`, and the industrial `line_shutdown` class resolves on it.

### Fixed
- **The tag vocabulary describes the classes a hub actually ships with.** Since
  2026-06-03 a hub seeds five universal intent classes and each deployment
  registers its own; `spec/TAG-VOCABULARY.md` was never updated. Its mapping
  table, which said it reflected "the default resolution tags configured at hub
  initialization", listed thirteen classes -- eight a hub does not have
  (`away_mode`, `bedtime_routine`, `monitor_health`, ...) -- and was wrong even
  for the five real ones. Its semantic-role section still said tags decide which
  intents include a device, which stopped being true with selection by
  capability. This mattered beyond the spec: `adapter_drafting.py` reads the
  file into the prompt of the model that drafts adapters. The mapping table now
  lists exactly the five seeded classes -- tags, actuators, sensors, urgency and
  location role -- and `tests/test_tag_vocabulary.py` compares both tables with
  the seed. A decision from June to keep `monitor_health` as "a technical API
  name" was taken three weeks after it stopped being one.
- The emergency snapshot's intent set no longer names `notify_family`, a class no
  hub has; a policy docstring's household example is now a cross-domain one.

### Removed
- **`docs/DEPLOYMENT-TAGS-GUIDE.md`.** It predated both the five-class set and
  selection by capability, and taught what is no longer true: that a bulb tagged
  only `light` is excluded from `save_energy` and `away_mode`, that bulbs should
  carry `climate`, that notifiers need `children_arrival`, that re-registering
  overwrites a manifest. Two documents on the same subject is how one of them
  went stale. What is still true, rewritten for current behavior -- verifying a
  deployment with `explain` and its reasons, updating a device, setting its
  location -- is now in `spec/TAG-VOCABULARY.md`. The adapter guide, which also
  said a device without the right tags is left out of every plan, points there.
  `docs/SCORING-WEIGHTS-ANALYSIS.md` is kept as the record of a measurement made
  on the thirteen-class set, with a note saying so.

### Removed
- **The family profile.** `FamilyProfile` modelled a household -- a family
  name, morning, bedtime and away routines, a bedtime -- with one city's
  timezone as the protocol's default. It was persisted, restored and reported in
  `/v1/status`, but no API could set it and nothing used its content; only a
  demo and a test (with the author's surname) ever created one. The project had
  already decided where it belongs (ROADMAP: FamilyOS is a separate project; "the
  protocol is the infrastructure, the domain is up to you"): a deployment that
  models a household expresses its routines as intent classes, its hours as
  policies and its rooms as locations. `/v1/status` no longer carries
  `family_profile`; `profile_loaded` is no longer emitted (the spec keeps it for
  older chains). A database from before keeps its table, unused; `manage.py
  clean` drops it, since it holds a family's name. Recorded in spec §10.5.

### Changed
- **What the MCP server tells an agent is in English.** Replies said
  "Acciones completadas", "Severidad", "WS clientes"; parameter descriptions an
  agent reads to use a tool said "Tipo de evento", "Datos adicionales del
  evento"; the status reply opened with a house and "Perfil: Familia". The
  `effect` parameter of `dosync_control_device` listed one brand of television's
  effects in a universal tool; it now says the device decides which names are
  valid. `tests/test_mcp_speaks_english.py` holds it: every reply label must be
  on a closed English list -- an allowed list, since the general guard's lists
  of forbidden words were defeated five times -- and every description must be
  free of accents and Spanish function words.
- **The intent priority map names only the universal classes.** It listed
  `morning_routine`, `bedtime_routine`, `away_mode`, `set_environment`,
  `remind_chore` and `save_energy` -- classes a hub does not have. A
  deployment's own classes take the default, as before.
- The resolver's comment for `context.actions` says what it is -- parameters an
  intent carries for a device tag -- instead of "FamilyProfile params".

### Added
- **The certification suite runs in CI, every tier, against a live hub.** The
  only CI job for it checked that `certify.py` compiled and described its tiers;
  nothing ever ran it, so its checks were written, counted and never executed.
  A new job starts a hub in certify mode -- authentication on with a known token,
  and a fixture policy file (`.github/certification/policies.json`) so the policy
  checks have a plan a policy modifies -- and requires basic, standard, emergency
  and conformance to certify, each on its own. Run for the first time, the suite
  passed 52 of its 56 checks; the 4 failures were the missing token and the
  missing policy file, which the job now supplies.
- **Conformance checks C13-C21 for protocol 0.5**: a location set by PATCH is
  kept and audited; a location restricts to what it contains, by segment; an
  `informs` class excludes nothing; a restricting emergency stays in its zone;
  an unknown location is refused outside an emergency and reaches every capable
  device in one; re-registration keeps the operator's location; and an emergency
  at an unknown location is accepted and recorded. The suite builds its own scene
  (probe devices and probe intent classes) and removes it whatever happens. It
  checks through `explain`, which executes nothing, because it also runs against
  hubs with physical devices. Checked against hubs that break each rule.
- **"Not applicable" in the certification report.** The one check that must
  fire a real emergency (C21) runs only in certify mode. Against a production hub
  it is recorded as not applicable, with its reason, and the tier's expected
  count drops by one: a pass would claim what nobody checked, a fail would make
  every production hub uncertifiable. The signed report lists it.

### Fixed
- **A basic certification could never certify.** The report expected 12 checks
  for a tier that runs 10, so every basic run ended "incomplete" -- invisible
  until the suite was run. The banner also printed a second, stale table of
  counts; there is now one.

### Changed
- **Protocol 0.5.** The protocol's own contract changed in this release -- a
  location in an intent's context now restricts where it acts, emergencies follow
  their class, new fields, responses and audit events -- while the protocol
  version still read 0.4. Another implementation following the 0.4 text to the
  letter would have behaved differently while declaring the same number. The
  specification now carries §10.5, "Changes in 0.5 (since 0.4)": the behavior
  changes, the additions, the deprecations, and how to migrate a client and an
  implementation. It also records a change made under 0.4 without a bump
  (selection by capability, 2026-09-04). §10.4 says what it had left implicit:
  before 1.0 a minor version may change behavior, only if it says so. The REST
  API stays `v1` -- no endpoint, field or type was removed or changed.
  GOVERNANCE.md no longer claims every protocol bump was additive.
- **The protocol version has one source.** `server.py` kept its own literal for
  the `X-DoSync-Protocol-Version` header, apart from `dosync.__protocol_version__`
  -- bumping one would have made `/v1/status` and the header disagree. A test now
  also requires the spec's §10 table and a "Changes in" section to match the
  package's protocol version.

### Deprecated
- **`room` as an alias of `location`** (PATCH, adoption, declarative files) --
  a household word in a protocol meant for plants, stores and vehicles. Removed
  after 2027-03-26. As §10.3 requires, a response to a request that used it
  carries `Deprecation` and `Sunset`; a declarative file using it is logged as a
  warning.

### Removed
- **Files that belonged to the reference deployment, not to the protocol.**
  `gpio_adapter.py` and `config/dosync-gpio.service` were one Raspberry Pi's
  motion and climate sensors: its pins, its device ids, a 35 degC threshold, and
  a household intent (`children_arrived_home`) that was no longer registered,
  so every detection was refused -- 1,837 times before it was noticed. That
  script now lives with the deployment that owns it. `fix_production_tags.py` was
  a one-off migration of that deployment's database, and
  `examples/devices_export.sql` an export of its device inventory that began
  with `DELETE FROM devices;` -- run by someone taking it for an example, it
  would have wiped their registry. `docs/DEPLOYMENT-LAYOUT.md` already drew this
  line; the test that guards it matches names and addresses, so these passed it.
  The adapter guide, the README and the site no longer list a shipped GPIO
  adapter; wiring sensors to a hub's own pins is documented as deployment code
  that reports events over the API.

### Changed
- **The guard against the removed endpoint covers the whole repository.**
  `POST /v1/intent` answers 410, and this project's own code called it twice:
  the GPIO script and the dashboard's intent buttons. The test checked only the
  GPIO script, so it could never have caught the dashboard. It now scans every
  tracked code file; the one allowed use is the route that answers 410.

### Fixed
- **A new device's first location is on the record.** `device_registered` named
  the device only. A later move is a `device_relocated` entry, but a declarative
  file placing a NEW device has no earlier location to move from, so where it was
  placed was recorded nowhere -- found on the reference hub while testing the
  declarative rules with a probe device. The entry now carries `location` when
  the device has one.

### Changed
- **A declarative file's location goes in the location field, and the file owns
  it.** `room:` was folded into the device's tags -- the last way a place was
  still stored as a tag, where it cannot be told apart from a category. Files
  now take `location:` (a path, so `plant-1/floor-2` works), with `room:` kept
  as an alias; a file declaring both with different values is refused, as is a
  malformed path. Every start re-registers declarative devices from their files,
  so the rules follow the operator's intent: a file that declares a location is
  the source of truth for it, and a move it causes is audited as
  `device_relocated` with the file as source; a file that declares none keeps
  the location the operator set with PATCH, instead of moving the device back to
  nowhere on every restart; and PATCH refuses (409) to change a location the file
  will re-apply, naming the file to edit. A device whose file used `room:` keeps
  matching the same place, now through the field; the place no longer appears
  among its tags.
- **The bundled examples teach this form.** They are also the template the
  adapter-drafting tool shows a model: `light-generic.yaml` said
  `room: hallway  # folded into tags; that is how DoSync matches location`. The
  six examples use `location:` (the conveyor as a path), the printer and the
  building-lighting example no longer repeat their place as a tag, and a test
  keeps it so. `INTENT-CLASSES-GUIDE.md` sent `"room": "OR-3"` in an intent's
  context -- a key the resolver does not read, so the example would have
  prepared every operating room; it now sends `"location": "or-3"`.

### Added
- **Devices have an operator-set, hierarchical `location`.** The protocol could
  restrict an intent to a place, but an operator had no safe, audited way to say
  where a device is: re-registering wiped the address the API hides, and
  `PATCH /v1/devices/{id}`'s `room` was stored nowhere and read by nothing -- the
  one thing its docstring says it exists for. The manifest now has a `location`
  path (`kitchen`, `plant-1/line-3/cell-2`, `building-b/floor-4/room-412`,
  `iss/us-lab/rack-4`): set by `PATCH` (`room` stays an alias) or at adoption,
  persisted, audited as `device_relocated`, and never touched when a device
  re-registers itself. A place contains everything below it, by whole segment
  (`plant-1/line-3` holds `.../cell-2`, not `plant-1/line-30`); a device placed
  above the requested place is not included. Any language, no vocabulary:
  ISA-95, Brick or IFC are examples of naming, never requirements. A location
  written as a tag still works, matched exactly. It is where a device was placed
  -- the live position of something that moves is telemetry, out of scope here.

### Changed
- **A location restricts in an emergency too, when the class says so.** The rule
  shipped days earlier -- "an emergency never narrows by location" -- was right
  for a house on fire and wrong for a plant: an emergency stop on line 3 would
  have stopped every line (ISO 13850 scopes it to the hazard zone). An emergency
  now follows its class's `location_role`, and the emergency force-inclusion of
  emergency-capable devices stays inside the zone. `ensure_safety` becomes
  `informs`, so a fire "in the kitchen" still reaches every alarm, as before.
  An emergency is never refused for its location: if no device is there it acts
  as an emergency without a location would, and records it -- an
  `emergency_location_not_found` audit entry, a `location_not_found` note in the
  response, `emergency_location_fallbacks` in `/v1/status` and the MCP status.
  Limits a deployment needs in emergencies go in policies (`BlockIntentPolicy`,
  a non-bypassing `DeviceExclusionPolicy`), which the spec now states correctly:
  it said an emergency "bypasses all policy constraints".

### Fixed
- **A restart no longer loses most of what a device declared.** `restore.py`
  rebuilt manifests by hand and read back only part of what `to_dict()` wrote:
  every actuator lost `params_schema`, `execution_model`, `supports_progress`,
  `supports_cancel`, `emits_telemetry` and `verify_with`; sensors lost `range`;
  `provenance` and `discovery_evidence` were dropped. After each restart,
  parameter validation stopped applying and a long-running action was treated as
  instant, until something re-registered the device. `CapabilityManifest.from_dict`
  is now the one inverse of `to_dict`, held to it by a round-trip test over a
  manifest with every field set.
- **A device declaring `verify_with` on its manifest can be registered.** The
  binding stayed an object inside `to_dict()` and `json.dumps` raised -- the
  documented place for it had never worked for a stored device.
- **Registration accepts what a device declares about its actions and sensors**
  (`execution_model`, `supports_progress`, `supports_cancel`, `emits_telemetry`,
  `verify_with`, sensor `range`); a drone registering over HTTP was stored as
  instant. And **re-registering never erases what it did not send**: the address
  (unless the adapter changed), `provenance` and `discovery_evidence` are kept.

### Fixed
- **The verify() scaling test no longer fails on a noisy CI runner.** It timed
  each chain size as the mean of three runs and required doubling the chain to
  cost under 3x. On GitHub's shared runner one measurement read 3.03x and failed
  the main job, while the same code measures ~2.1x locally in every run, with
  and without the audit lock (checked: medians 2.09 and 2.08 over 15 runs each).
  Each size is now the best of seven runs: noise only adds time, so the minimum
  is the run closest to the algorithm's cost. The guard keeps its purpose --
  with the O(n^2) leaf scan put back it fails at 3.8x -- and it passed 20 runs
  in a row. It was the suite's only test that asserts on measured time.

### Fixed
- **The declared-floor CI job tests the floor again.** When the MCP tests started
  importing the real server (afc96d5), `mcp` was added to that job's install --
  after the floor. pip then lifted starlette to 1.x and pydantic from 2.7.0 to
  2.13, so the job stopped testing the versions `requirements.txt` declares, and
  fastapi 0.115.0 could not even import against the new starlette: five test
  files failed to collect and the job exited 2. `mcp` is the optional `[mcp]`
  extra, not part of that floor, and it cannot be: no `mcp` 1.x resolves with
  pydantic 2.7.0 and jsonschema 4.18 (ResolutionImpossible). The job no longer
  installs it, and names the four tests that exercise the extra instead of
  skipping them; they run in the main job, which installs it. Consequence
  recorded, not yet acted on: installing `dosync[mcp]` always lifts pydantic,
  jsonschema and fastapi above the declared floor -- the extra has a higher floor
  nobody has declared.

### Fixed
- **`dosync_get_scenarios` no longer tells the agent a location can confine an
  emergency.** It labelled each class `(location: restricts)` from the column
  alone, including the three emergency classes -- read by an agent as "a
  location narrows the safety response to one room", the opposite of what the
  hub does. Restricting classes now read `(location: restricts, except in an
  emergency)`.

### Changed
- **A location in the context restricts where an intent acts.** Since the
  capability gate (2026-09-04) a device takes part when it declares what the
  intent needs, and `context.location` only added points -- so every capable
  device acted wherever it was. Measured on the reference hub: an intent for
  the main bedroom light, with `location: "main-bedroom"`, resolved to every
  light in the house; `control_access` with `unlock` would have opened every
  lock that could open. The tag vocabulary promised the opposite ("location is
  what makes a targeted intent targeted"), the MCP described `location` as the
  place to act, and the spec still said devices are "selected on tag match",
  which stopped being true on 2026-09-04.

  An intent class now declares `location_role`. `"restricts"` (the default):
  with a location in the context, only devices tagged with it act, and
  `explain` reports the rest as excluded with the reason. `"informs"`: the
  location only says where the situation is -- `alert_anomaly` and `notify`,
  whose notifier is in no room; restricting them would silence the alert. An
  `emergency` never narrows by location: evacuating means every exit, and a
  deployment that must narrow an emergency says so in a policy. A restricting
  location that no registered device declares is refused with `422` and counted
  as `unknown_location`, rather than resolving to an empty plan that "completes"
  with nothing done.

  Additive migration: the column defaults to `"restricts"`, the narrower
  reading, so a class from before it cannot widen; the five universals declare
  their role in the seed, which reconciles existing databases. `POST
  /v1/intent-classes` takes `location_role` (omitting it keeps the class's
  current value) and `GET` lists it; `dosync_get_scenarios` shows it per
  intent, so an agent knows what a location will do. Measured with
  `tools/recall_benchmark.py` on all five registries before and after: every
  case resolves to exactly the same devices -- none of the corpora carries a
  location, so this confirms no regression and cannot measure the new
  restriction, which is covered by tests. The contract test for the open
  location namespace keeps its guarantee (any operator-defined string works)
  and now asserts the restriction for `"restricts"` and the ranking for
  `"informs"`; it had pinned the old premise that a device elsewhere still acts.

### Fixed
- **`explain` and `resolve` agree on a status query.** For `report_status`,
  `resolve` applied the status scope (dropping devices that report only their
  own state) while `explain` listed every sensing device. Both now read one
  function. Also: the MCP's `message` field description was in Spanish and its
  context description spoke of "home intents".

### Fixed
- **`dosync_get_scenarios` lists the intents the hub actually has.** The MCP tool
  returned a hardcoded text that had drifted from the hub: on the reference hub
  it offered six intents that were not registered (`bedtime_routine`,
  `morning_routine`, `away_mode` and others -- each would have been refused as
  `not_registered`) and left out some that were. The same file already built
  `dosync_fire_intent`'s list from `GET /v1/intent-classes` so the MCP would not
  carry a copy that diverges; this tool had been left out of that change. It now
  reads the same endpoint and lists each intent with its urgency and description,
  most urgent first, noting which need geographic context. If the hub cannot be
  reached it says so and lists nothing, rather than a guess.

### Fixed
- **The WiZ adapter no longer leaks a socket every time a bulb does not answer.**
  Both bulb calls (actions and state reads) closed the connection on the success
  path only. A bulb powered off at the wall raises, so the close was skipped and
  the UDP socket stayed open for the life of the process -- the garbage
  collector did not reclaim it. The background state refresher polls every bulb
  each minute, so every unreachable bulb leaked one socket a minute: the
  reference hub had 8,225 open sockets, growing by eight a minute, on its way to
  the process's open-file limit. The close now runs in a `finally`, and a failed
  close does not mask the call's result. Found from a pywizlight "Exception
  ignored while calling deallocator" warning in the test run. WiZ is a reference
  adapter -- it registers only when `pywizlight` is installed, and ships as the
  worked example of how an adapter is written -- so the lasting fix is the rule
  it broke, now written into the adapter contract (`docs/ADAPTER-GUIDE.md`):
  release what a call opens even when the call fails, and never block the event
  loop. Every other bundled adapter already did both.

### Added
- **Refused intents are counted by reason and shown where an operator looks.**
  On the reference hub a sensor script fired an intent that was no longer
  registered, 1,837 times. The hub refused and counted every one -- but only in
  `/metrics`, as `dosync_intents_total{intent_class="_invalid"}`, which does not
  say why and which nobody was reading. A new counter,
  `dosync_intent_rejections_total{reason}` (`invalid_name`, `not_registered`,
  `invalid_urgency`, `idempotency_conflict`), records why; `/v1/status` reports
  it as `intents_rejected`, beside `progress_cb_failures`; and the MCP status
  tool shows a line whenever any were refused. The existing counter keeps its
  labels. Labels stay bounded: reasons are fixed values, never the request
  string.

### Fixed
- **A refused intent asking for `warning` urgency is labelled `warning`.** The
  urgency label list was a copy that omitted it, so those refusals were labelled
  `_invalid`; the list is now derived from `Urgency`. And a reused idempotency
  key refused with 409 is now counted, like every other refusal.
- **149 tests that could not fail now can.** Thirteen test files -- composite
  operations and orchestration, composition kinds, geo, the four MAVLink
  suites, operation guards and supervisor, and the route composer -- asserted
  through a `check()` helper that printed a mark and bumped a counter. Pytest
  fails a test on an exception, not on a print, so a false condition left the
  test green: they caught crashes, never wrong results. One was false for days
  (the geofence regression fixed above). Each helper now raises on a false
  condition; run as scripts, the files still report every failure and exit
  non-zero. Measured before the change: with the helpers raising, all 149 pass
  once the geofence fix is in, so nothing else was hiding.
  `tests/test_check_helpers_can_fail.py` fails if a `check()` helper that
  cannot raise is added again.

### Fixed
- **The MCP server's own code is now under test.** CI installed the package
  without extras and `mcp` lives in the `[mcp]` extra, so `dosync.mcp_server` --
  the interface an agent uses -- was never imported by the suite. The tests for
  its dynamic intent list exercised a hand-copied duplicate of
  `_intent_property_schema` that had already drifted from the real one, and
  reported through a `check()` helper that printed instead of failing: forced
  false, they still passed. `mcp>=1.0.0,<2.0` is now a declared test dependency
  (`requirements-dev.txt` and the declared-floor CI job), the tests call the real
  function with the hub request stubbed, and importing the server without `mcp`
  exits with an error rather than skipping. It also means an SDK incompatibility
  like the 2.x one that broke `list_tools()` fails in CI instead of on an
  operator's machine.

### Fixed
- **Composite intents are governed by the policy engine again.** A regression
  from the 10th extraction (`CompositeExecutor`, 733d0aa), found by making a
  silent test assert. `server.py` builds the hub first and installs the policy
  engine afterwards (`hub.policy_engine = policy_engine`; the hub starts with
  `None`). The extraction passed the policy engine to `CompositeExecutor` as a
  constructor argument, which froze that initial `None`: every composite step was
  dispatched with no policy at all -- no geofence, no rate limit, no deployment
  policy. A 100 m geofence let a 1000 m waypoint through; on the reference hub
  this was the case from 2026-09-20 to this fix. The same freeze hit
  `hub.resolver` in `PlanExecutor` and `StateRefresher` (9th and 11th
  extractions), which kept the built-in resolver after `server.py` installed an
  external one. The three collaborators now read every service from the hub at
  the moment of use, as the code did before it moved out of hub.py.
  `tests/test_collaborators_read_the_live_hub.py` replaces each service on the
  hub and checks every collaborator sees the replacement, and flies the geofence
  case with a real assertion. The test that should have caught it,
  `test_admission_geofence_blocks_out_of_range_step`, reported the failure
  through a `check()` helper that prints instead of failing -- it has been green
  over a false condition since the extraction.

### Fixed
- **The dashboard's intent buttons work again.** They posted to
  `POST /v1/intent`, which answers `410 Gone` on purpose, so every button showed
  a "410 Gone" toast and fired nothing. The same stale path had already dropped
  70 intents once, from `gpio_adapter.py`; the dashboard was the caller left
  behind. It now fires through `POST /v1/intent/async` and polls
  `GET /v1/intent/{id}` until the outcome is known, reporting an intent still
  running after 30 s instead of waiting forever.
- **The dashboard's audit panel asks for the 30 entries it shows** instead of the
  whole live chain -- a request it makes on every device event over the
  WebSocket, so on the reference hub every sensor reading made the hub serialize
  10,000 entries.

### Added
- **`GET /v1/audit` takes an optional `limit`.** The endpoint returned every
  live entry -- 10,000 on a busy hub by default -- so a caller wanting the last
  few threw almost all of it away. `limit` returns the most recent N (1-1000)
  while `count` still reports the full total and `integrity` still verifies the
  whole chain, and omitting it keeps the previous behaviour. The MCP audit tool
  now asks for the entries it is about to show instead of pulling the chain and
  slicing it locally.

### Fixed
- **Reading a Home Assistant sensor no longer fails, and no longer gets the
  device excluded.** Every action was translated into a service call
  (`POST /api/services/{domain}/{service}`), and `read_sensors` had no
  translation, so it fell through to the default -- `turn_on`. Home Assistant
  answered `400` for an entity with no such service, the action failed, and the
  hub read that as the device not responding and excluded it for ~30 minutes.
  On the reference hub, two binary sensors failed on every `report_status`.
  `read_sensors` is now a state query (`GET /api/states/{entity_id}`, which the
  bridge already spoke) reported as the sensors the device declares -- `state`
  for a binary entity, `value` for a numeric one (as a number, not the string
  Home Assistant sends), `brightness`, `current_temp`, `target_temp`, `position`
  -- under the same `readings` shape every other read answers with.

### Fixed
- **Every test file passes on its own.** `server.py` decides at import time
  whether requests need a token (`DOSYNC_AUTH`, default on), so the first test
  to import it fixed auth for the whole run. Several modules set
  `DOSYNC_AUTH=false` before importing it and never restored it, and everything
  after them passed by inheriting that: run on its own, a file that relied on it
  got 401. Seven did -- including the lightweight-heartbeat tests, whose fixture
  provisioned a device over HTTP, got 401, and failed deriving a key from `None`.
  `conftest.py` now sets the suite's auth mode once, before anything is imported,
  the same way it already fixed `DOSYNC_DB` for the same reason. Since the suite
  runs with auth off, `tests/test_server_enforces_auth.py` switches it on against
  the real server and checks that no token and an invalid token are refused and a
  valid one is accepted -- nothing covered that before.

### Fixed
- **Device health counts each real action once, and never a simulated one.**
  Two recorders wrote the same row: `AdapterExecutor` recorded every adapter
  execution and `_TimedExecutor` -- the wrapper every path goes through --
  recorded it again, so every real action counted twice in a device's success
  rate. The chokepoint test asserted `total >= 1`, which two rows satisfy. The
  health record now lives only in `_TimedExecutor`. It also counted simulated
  results: a device whose adapter is missing or unavailable is answered by
  `SimulatedExecutor` with `success=True, simulated=True` -- nothing reached the
  device -- and that went into its history as a success and refreshed it as
  reachable. On the reference hub, sensors whose adapter was unavailable read as
  100% healthy. A simulated result is now neither a health signal nor a
  reachability refresh, and `action_execution_seconds` labels it
  `result="simulated"` instead of counting it as a success. Found on the
  reference hub, where one failed direct action produced two health rows.

### Fixed
- **Direct actions are recorded like every other action.** `_TimedExecutor`
  does more than time an action: it records it in device health (the
  success-rate history behind `/v1/health/devices`, and the reachability
  refresh) and runs the independent `verify_with` check. Its comment called it
  the single chokepoint all execution paths go through, but only
  `execute_intent` wrapped the executor. `POST /v1/device/action` -- the path the
  MCP device-control tool uses -- called it bare, so a direct action left no
  latency metric and no health record: a lamp that failed on it did not count as
  a failure anywhere. Found on the reference hub, where a failed direct action
  was missing from `action_execution_seconds`. Both paths now go through
  `DoSyncHub.instrumented()`, which also no longer depends on the metrics module
  (it did: without metrics, health and verification were switched off too).
- **The direct-action governance tests no longer depend on test order.** Run on
  their own, five of eight returned 401: they passed only because an earlier test
  had imported the server with `DOSYNC_AUTH=false`. They now authenticate with a
  real token, like any caller.

### Fixed
- **Four modules no longer refer to names they never imported.** Each one
  raised NameError only on the path that reached it, so the full suite stayed
  green while the bug shipped:
  - `restore.py` used `time` without importing it. Every presence signal failed
    to restore on startup, and occupancy started empty after each restart. The
    failure was caught and logged per signal, never raised.
  - `execution.py` used the optional metrics module without importing it, so
    `action_execution_seconds` recorded nothing. The NameError sat inside a
    `try/except: pass`.
  - `adapters/mqtt.py` and `adapters/notifications.py` called `failure_reason()`
    without importing it: a failed publish or SMS raised NameError from its own
    error handler instead of reporting why it failed. Shipped in 0.6.1–0.6.3.
  The first two came from the extraction of those modules out of hub.py; the
  missing `import os` in state_refresh.py, fixed earlier, was the same shape.

### Added
- **A static check for undefined names runs with the suite.**
  `tests/test_no_undefined_names.py` runs pyflakes over the whole package and
  fails on any undefined name -- the one class of bug above that tests only find
  when they happen to execute the exact line. Type-only annotations moved behind
  `TYPE_CHECKING` so the check starts at zero. pyflakes is now a declared test
  dependency (requirements-dev.txt and the declared-floor CI job); if it is
  missing the check errors instead of skipping. Behaviour behind the two silent
  bugs is pinned in `tests/test_undefined_name_regressions.py`.

### Fixed
- **verify() no longer cries tampering on a sound chain under concurrent writes.**
  The database lock added earlier serialized database writes; it did not touch
  the audit log's in-memory chain. verify() walks _entries -- and rebuilds it via
  collapse/drop -- while append() mutates it from other request threads, and
  archiving snapshots the entries, writes a segment, then rebuilds the list. A
  verify() landing mid-write read a half-updated chain and returned
  integrity=false on a chain that was in fact intact; an append landing
  mid-archive could be dropped when the list was rebuilt. On the reference hub
  this surfaced as an intermittent audit_integrity:false on /v1/status -- the
  very "cries wolf during normal operation" the head-mark logic was written to
  avoid, reappearing one layer down. A reentrant lock on the audit log now
  serializes append, verify, entries, flush_head and archive. Guarded by a race
  test that hammers append() from four threads while verifying, failing under
  the missing lock.

- **The background state refresher starts again.**
  The eleventh extraction moved the refresh loop to state_refresh.py but left
  `import os` behind: with the default interval (interval=None, the server's
  path) the loop read os.environ["DOSYNC_STATE_REFRESH_INTERVAL"] and died with
  NameError before it logged "started" -- so on the reference hub active health
  probing silently stopped running. Every test passed an explicit interval, so
  none exercised the os.environ read; the full suite stayed green while the real
  startup path was broken. Fixed by restoring the import, and guarded by a test
  that fires the interval=None path exactly as the server does, failing under
  the missing import.

- **A hashless in-memory audit entry no longer crashes verify() (and /v1/status).**
  An entry with no `hash` key appeared in the live chain in memory -- the
  persisted chain was clean, every stored entry hashed -- and crashed verify()
  on every /v1/status poll: the chain walk read `e["hash"]` directly (the one
  place it did not use `.get`), and the re-hash in verify() popped the same key.
  An entry with no hash cannot be a chain link and cannot be verified; it is a
  memory artifact, like the duplicate a restart race can leave. It is now dropped
  and reported once before the chain is walked, exactly as a duplicate is, and
  the walk uses `.get` throughout so it cannot crash on one either. Where the
  artifact comes from is not yet identified -- it could not be reproduced from
  the archive/restore cycle or from concurrent appends -- so this closes the
  crash and surfaces the artifact (the log names how many) rather than claiming
  to fix its source.

- **Every database write is serialized, so transactions stop interfering.**
  The hub opened one SQLite connection and shared it across FastAPI's thread
  pool. Two requests committing on it interfered: one thread's write would
  commit another thread's open transaction. On the reference hub (Python 3.11)
  that surfaced as `sqlite3.OperationalError: cannot commit - no transaction is
  active` in the auth path -- twice in forty minutes, whenever a request raced
  another write. On Python 3.12 the same race is silent, which is worse: a
  partial write committed, or a rollback undone, by an unrelated request.

  A reentrant lock now serializes every write. `_cursor` holds it for the whole
  operation; the raw writers that do not go through `_cursor` -- rate-limit
  events, operations, device tokens, emergency snapshots, intent classes --
  carry an `@_synchronized` decorator that takes the same lock. Reads are
  untouched. Guarded by tests that let one thread roll a write back while
  another commits, failing under the matching mutation on both the `_cursor`
  and the raw path.

- **verify() scales linearly again, so `/v1/status` stops hanging.**
  verify() runs on every `/v1/status` request, and it built its leaf set with
  an O(n^2) scan -- `e not in entries`, a linear list search repeated once per
  entry. On the reference hub's 10,000-entry chain that was 1.7 seconds a
  request; before archiving was unblocked and the chain was 35,000, it timed
  out -- which is why the dashboard's polling hung the endpoint.

  `entries` (the ordered chain) holds the same objects as the live list, so
  membership is identity, not equality. Building the leaf set from an id() set
  -- the way `_note_leaves` already did -- makes it O(n): verify() dropped from
  1,766 ms to 75 ms on a 10k chain, and doubling the chain now roughly doubles
  the time instead of quadrupling it. Guarded by a scaling test that fails if
  the quadratic returns.

- **Archiving no longer refuses a chain that verifies: the two verifiers now agree.**
  The reference hub stopped archiving on 6 September and its live chain grew
  from 21,000 entries to 35,000 in eight days -- unbounded, slowing every
  restart and hanging `/v1/status`. The chain was intact: walking it gave one
  leaf, the archive marker a concurrent write left on 6 September. But
  `maybe_archive` gated on `audit_backup.verify_entries`, a naive linear check
  that reads entries in list order and refuses at the first leaf -- while
  `AuditLog.verify`, rewritten in September to walk by links, accepted the same
  chain. One property, two implementations, drifted apart: the archive path
  refused what the live chain trusted.

  There is now one chain walk, `walk_chain`. `AuditLog.verify` and
  `verify_entries` both route through it, so the live chain, segments and
  backups read the record by the same leaf-tolerant rule. A leaf verifies; a
  real deletion still returns None. Segments may now carry a leaf and still
  verify, so archiving a block that contains one -- as the reference hub's
  did -- writes an archive that reads back sound.

  Unblocking archiving also caps the live chain at its keep, which bounds the
  per-request verification cost -- the same growth that was hanging
  `/v1/status`. Found by measurement: the walk on the database gave one leaf,
  the archive check gave a refusal, and the gap was two verifiers. Reproduced
  in tests that fail under the matching mutation.

- **A block of the chain duplicated in memory is no longer read as leaves.**
  After a restart on 13 September the hub reported sixty leaves the database did
  not have. The chain on disk was linear and whole -- walking it gave one leaf,
  the known archive marker. The sixty lived only in `_entries`: a restart race
  left a contiguous block of the chain in memory twice, and the walk read each
  twin as a leaf beside a chain that still verified -- sixty spurious warnings
  against a record that was intact.

  Two entries with the same hash are the same entry -- a hash is content, not a
  name -- so verification now collapses `_entries` to one entry per hash before
  walking. A memory artifact is no longer read as a break in the record. When
  duplicates are found they are removed and reported once, so the artifact is
  seen rather than masked or misreported.

  `load_audit_log` also stops ordering by `timestamp`: a clock can reorder a
  linked structure, insertion (`id`) cannot. Same defect removed from
  verification, on the last surface that still carried it.

  Found by measurement, not by reasoning -- the walk on the database gave one
  leaf, the hub gave sixty, and the gap is the duplicate. Reproduced in a test
  that fails under the matching mutation.

### Changed
- **Active state refresh extracted to `dosync/state_refresh.py` -- the eleventh and last.**
  The background loop that probes every adapter-backed device's get_state() to
  keep health current, without executing anything, moved to a StateRefresher
  taking the three services it uses (resolver, device health, registry). The
  event-loop task that drives it stays owned by the server; StateRefresher
  provides the coroutine. hub.py drops from 1,091 to 991 lines.
  start_state_refresh and _state_refresh_cycle stay as thin delegates. With this
  the eleven responsibilities identified for extraction are all out of hub.py:
  what remains -- execute_intent, register_device, execute_phased, the
  unexecutable-device diagnostics, the collaborator wiring and the delegates --
  is the orchestrator and the hub's own jobs. The core is closed.

- **Composite-intent orchestration extracted to `dosync/composite_executor.py`.**
  The tenth of the eleven: how a composition intent (inspect_area) runs as a
  supervised, closed-loop sequence -- compose the route, build the
  CompositeOperation, wire the OperationSupervisor to the hub's services, and
  drive it to a terminal state. A ~240-line cluster in hub.py, moved to a
  CompositeExecutor that takes the three hub services it uses (audit log,
  database, policy engine) plus the plan executor's action-execution-model
  classifier. hub.py drops from 1,330 to 1,091 lines. execute_composite_intent
  and _route_composite_intent stay as thin delegates. _resolve_verify_bindings,
  which sits in the same section but resolves verify bindings for every intent
  (not only composites), correctly stayed in the hub. No behaviour change.

- **The plan execution engine extracted to `dosync/plan_executor.py`.**
  The ninth of the eleven: how a resolved plan runs against devices --
  policy-aware execution, the parallel / abort / retry strategies, parameter
  validation, splitting a plan by execution model, and starting long-running
  actions -- was a ~290-line cluster in hub.py. Moved to a PlanExecutor that
  takes the five hub services it uses (resolver, device health, audit log,
  capability registry, database) and owns the progress-callback failure counter
  it maintains, which the hub re-exposes as a property. hub.py drops from 1,591
  to 1,325 lines. The methods execute_intent, the composite section, and three
  tests call by name stay as thin delegates, so every caller keeps working. No
  behaviour change; the DOSYNC_INTENT_TIMEOUT row in the generated
  CONFIGURATION.md is refreshed only because the setting's default now reads
  from the new file.

- **apply_telemetry extracted to `dosync/telemetry.py`.**
  The eighth of the eleven: the generic bridge between a telemetry-emitting
  adapter and the operation state machine -- find the device's active operation,
  reconcile the fact, persist, audit -- depended on nothing of the hub beyond
  the database and the audit log, which it now takes as arguments. hub.py drops
  from 1,660 to 1,591 lines. `hub.apply_telemetry` stays as a thin delegate, so
  every caller keeps working. No behaviour change, guarded directly in
  tests/test_telemetry.py.

- **OccupancyEngine extracted to `dosync/occupancy.py`.**
  The seventh of the eleven: the presence-signal aggregator that infers whether
  the home is occupied -- the confidence-weighted vote, the five-minute TTL, the
  per-device replace -- was a self-contained state machine sharing a file with
  the orchestrator that reads it. hub.py drops from 1,744 to 1,660 lines.
  Re-exported from hub; the seam touches two modules (nothing outside hub
  referenced it). No behaviour change, guarded directly in
  tests/test_occupancy.py.

- **CapabilityRegistry extracted to `dosync/registry.py`.**
  The sixth of the eleven responsibilities out of hub.py: the device-manifest
  store and its queries -- the inverted tag index, the emergency and actuator
  lookups -- were a self-contained thing sharing a file with the orchestrator
  that consults them. hub.py drops from 1,882 to 1,744 lines. Re-exported from
  hub so every existing import keeps working; the sensor-type warning moved with
  it (its only caller), and `is_quarantined` stays in resolvers and is imported.
  No behaviour change: the seam touches two modules, and the registry's contract
  is now guarded directly in tests/test_registry.py.

- **A leaf is a property of the chain, reported once -- not on every `verify()`.**
  The warning lived inside the chain walk, which runs on every verification, so
  a hub whose dashboard polled `/v1/status` logged the same known leaf 123 times
  in 45 minutes. That is precisely how a guardian teaches an operator to ignore
  it -- the pattern this project names elsewhere and had reproduced in its own
  log.

  The walk no longer warns. `verify()` records the current leaves as state and
  logs each one a single time, and `/v1/status` now carries `audit_leaves`, so a
  reader sees the leaf as data rather than as a repeating line. Verification is
  unchanged: `verify()` still returns the same bool and accepts the same chains
  -- the warning was always a side effect.

  The warning is also suppressed while the chain is restoring. It loads one
  entry at a time, so a `verify()` racing startup sees the last-loaded entry with
  no successor yet and read it as a leaf -- the isolated 10:34:13 false positive
  of 6 September, now explained and silenced.

### Fixed
- **The hole a leaf leaves in the sequence is no longer read as truncation.**
  On the production hub the chain verified, the leaf was reported by name, and
  verification still returned False — for the gap that same leaf had left:
  147171 to 147173, with 147172 sitting right there as the entry it had just
  warned about.

  A gap now passes only when **every number in it belongs to an entry still
  present in the log.** Missing from the sequence is not missing from the
  record. An unexplained gap fails exactly as before.

  **Three tests written for this, and mutation showed two of them proved
  nothing:**

  The leaf test gave the leaf and the next entry the same sequence number, so
  the walk saw no gap at all and never exercised the rule.

  The unexplained-gap test renumbered an existing entry, which changes its
  content and breaks its hash — it failed on the hash check and never reached
  the rule. Now the gap is made by skipping numbers on the way in, so nothing
  is altered.

  Both now fail under their matching mutation and pass otherwise. That is the
  third time today a test ran, passed, and asserted nothing: the previous two
  were the branch choice in the chain walk, and this pair.


### Fixed
- **A leaf is reported; a deletion still fails.** Verification walked the chain
  as of this morning, and refused anything it could not reach in full — which
  refused the production chain, because that chain has a leaf.

  **6 September, 11:23:22.** The archiver computed a marker from the chain head
  and began writing a 659 KB segment. In the same millisecond eleven WiZ
  devices registered and moved the head on. The marker persisted afterwards: it
  is intact, its predecessor is in the chain, and nothing chains from it.
  Measured on the hub — 20,904 of 20,905 entries reachable, zero orphans, one
  shared predecessor.

  **A leaf is not a missing entry, and they are distinguishable.** Deleting
  from the middle leaves the walk unable to continue; a leaf leaves the walk
  complete with one entry beside it. The first still fails. The second verifies
  and warns, because refusing the whole chain costs an operator twenty thousand
  verified entries over one that is provably fine and describes a segment
  sitting on disk with its hash.

  **Nothing is rewritten.** The chain will verify on the production hub as it
  stands.

  Two things this took three attempts to get right, both caught by mutation:

  A shared predecessor was treated as a forged history. That refused the real
  chain. A fork where one branch continues and the other does not is a leaf;
  a fork where **both** continue is two histories, and that is what fails now.

  And the walk chose whichever candidate came first. Replacing the rule with
  exactly that passed every test in the file — insertion order happened to be
  right in all of them. **The leaf can arrive first**: on 6 September the
  marker was written before the entry that overtook it, and following it would
  abandon everything behind the other branch. Now tested.


### Fixed
- **Audit verification walks the chain instead of trusting stored order.** A
  production hub reported corruption over an intact chain: the archiver
  computed a marker, spent a second writing a 1.4 MB segment to disk, and
  persisted after a sensor had already written, so `ORDER BY timestamp, id`
  returned two entries the wrong way round. Both checks failed — the
  `prev_hash` link and the requirement that sequence numbers be consecutive.

  **Reconstructing a linked structure by sorting on a clock is using a weak
  source while holding a strong one.** Every entry names the hash of the one
  before it; that is the order, and now it is the order verification reads.

  This changes how the entries are walked, never what is accepted. The three
  detections are unchanged and each has a test:

  **Altered** — the hash no longer matches the content, in any order.
  **Removed from the middle** — every surviving link is intact, so the walk is
  what catches it: it cannot reach the entries past the gap. `_in_chain_order`
  returns `None` rather than the part it could reach, because a shorter chain
  that links is exactly what someone deleting an inconvenient entry would
  leave.
  **Truncated tail** — links cannot see this at all, so it still rests on the
  head mark recorded elsewhere, which the reordering leaves working.

  A fourth case the old code could not express: **two entries claiming the same
  predecessor.** No honest append produces a fork, and a walk would otherwise
  follow one branch and ignore the other.

  Verified by mutation, one test per defect: removing the reordering fails the
  out-of-order test and nothing else; accepting a partial walk fails the
  deleted-entry test and nothing else.

  The production chain needs no repair. It was never corrupt — 9,998 → 10,000
  → 9,999 chains correctly — and it verifies under this change without a byte
  being rewritten.


### Diagnosed
- **`audit_integrity: False` in production, and nothing was tampered with.**
  12,394 entries, reported broken at index 9999. The sequence numbers give the
  mechanism away:

  ```
  [9998]  seq=147170  device_event
  [9999]  seq=147172  audit_archived     <- reads as broken
  [10000] seq=147171  device_event
  ```

  The hashes chain 9998 → 10000 → 9999. **The chain is intact; the order it is
  read back in is not.**

  `append` sets `timestamp` when it computes an entry. The archiver computes its
  marker, writes a 1.4 MB segment to disk, and persists afterwards — and a
  sensor emitting every thirty seconds slipped an entry into that window with an
  earlier timestamp. `ORDER BY timestamp, id` then returns them the wrong way
  round. Twenty-three archive markers in the chain; one is misplaced.

  **The archiving guard did its job**: it refused to archive from a chain that
  does not verify, rather than sealing the inconsistency into a segment that
  would later read as trusted history.

  Tests added, no fix yet. The first reproduces the failure from its own data
  and shows that following `prev_hash` recovers the written order with no
  reference to any clock.

  The second is a correction of two earlier attempts. It claimed concurrent
  writers could take the same sequence number; they cannot under CPython,
  because nothing between reading `_next_seq` and incrementing it releases the
  GIL. Both versions passed while demonstrating nothing — including one with a
  deliberately slow persistence callback, which does not help because the
  callback runs after the critical section. **The guarantee is real and
  accidental**: it rests on the GIL and on entries being small, neither of which
  `append` states or checks.


### Changed
- **Restoration moved to `dosync/restore.py`.** 140 lines that run once at
  startup, read five things from the database — devices, audit chain, occupancy,
  family profile, device state — and call nothing back. That one-way flow is why
  they extracted cleanly, and a test now pins it: a call into `execute_intent` or
  a resolver would make startup order matter in a way it currently does not.

  `hub.py`: 2,020 → 1,878 lines. Five of eleven responsibilities extracted.

  The code is identical apart from five attribute renames, verified by AST.

### Corrected
- **`register_device` is not a registry method, and the plan said it was.** The
  inventory listed it for this phase as registration logic belonging in
  `CapabilityRegistry`. Reading it first showed otherwise: it fires an
  `alert_anomaly` intent when a device's capabilities change without a firmware
  bump. **That is a security path, not registration.**

  Its own comments record that the path was dead for months — it called
  `execute_intent` with no executor, raised `TypeError` on every anomaly, and a
  bare `except` swallowed it whole, so the alert had never once fired. The
  anomaly was always audited; only the dispatch was missing.

  Moving that into a registry would bury a security decision inside a data
  structure. It stays in the hub, which is where orchestration belongs — the
  same conclusion `execute_intent` reached for the same reason.


### Fixed
- **Device ownership is declared, not inferred from a name.** The absence check
  read `device_id.startswith("ha-")`, because no manifest ever set `adapter` —
  a naming convention doing the work of a declared field, which is the shape of
  defect this project keeps finding.

  Both adapters now declare it. With ownership stated, absence detection works
  for any adapter that can enumerate its devices, rather than only for the one
  whose devices happen to share a prefix.

  **The first version of the ownership test failed, correctly.** It was written
  as `declared == ours OR the name starts with ha-`, so this bridge claimed a
  GPIO device called `ha-looking-name` and marked it absent. The prefix is a
  fallback for devices registered before this change, and a fallback that
  overrides an explicit answer is not a fallback: it now applies only when
  nothing is declared.

  Two assertions in that test, one per direction — a device that declares this
  adapter and is named nothing like it, and a device named like it that declares
  another adapter.

  Also caught here: the operator-data guard rejected the first draft of a
  comment for naming real device ids from the reference deployment.


### Fixed
- **The GPIO sensors declared an event name as their sensor type, and emitted
  events they never declared.** The PIR typed its sensor `motion_detected` — the
  id of the event this same script fires — so it matched no intent asking for
  `motion`, which is the measurement. Type is now `motion`.

  Both devices were emitting events the manifest did not mention:
  `motion_detected` from the PIR and `sensor_reading` from the DHT22. The hub
  accepted them, so nothing looked wrong. Both are declared now.

  **That absence is why the registry guard could not have caught this.** It
  compares a sensor type against the device's own declared events, and there
  were none — the defect was invisible to the check written for it. Verified
  after the fix: with the event declared, registering the old manifest warns;
  the corrected one does not.

  The DHT22 was correctly typed all along, which is why it kept resolving into
  `alert_anomaly` while the PIR did not.

  Also translated: `PIR — Sensor de movimiento` and `DHT22 — Temperatura y
  Humedad`. Device names reach an agent asking what a device is.


### Added
- **Health says when a device is simply gone.** Absence was recorded in the
  manifest two days ago and nothing showed it, so a device whose source no
  longer lists it still read as `success_rate: 0.0` with dozens of attempts —
  identical to one that is present and failing. One needs the device fixed, the
  other needs it removed, and the operator could not tell which they were
  looking at.

  `/v1/health/devices` now carries `absent_since` on the entries that have it,
  and a `total_absent` count. Attached rather than filtered: a device that
  stopped being reported still has a history worth reading, and hiding it would
  replace an ambiguous answer with a missing one.

- **Registering a sensor typed with the device's own event id warns.** The
  deployment's PIR declared `motion_detected` as a sensor type. That name exists
  in this project — the policy engine weights `motion_detected at night` as a
  possible intrusion — but as an event, not a measurement. The device fell out
  of every alert asking for `motion` and nothing flagged it, because nothing
  knew the two vocabularies were distinct.

  A warning and not a rejection: unknown sensor types are allowed by design, so
  that a Home Assistant `device_class` DoSync has never seen arrives as itself
  rather than flattened. Refusing here would close that door to catch a naming
  slip.

  The signal is narrow on purpose — the type must match an event id the **same**
  device declares. Two devices in one deployment using each other's vocabulary
  is not evidence of anything. A test pins that a correctly named sensor emitting
  `motion_detected` does not warn: a guard that fires on correct manifests gets
  ignored.


### Fixed
- **Two more, and they were the other half of a family already added.**
  `Generando PKI...` and `Escaneando y registrando...` — gerunds. The
  participles went into the word list an hour earlier and these survived,
  because **a word list holds whichever half you happened to be looking at.**

  Both were found by reading the output on the deployment, again. One of them
  begins with `\n`, so an earlier extraction that truncated its output had never
  shown it at all — the reading only worked the time it was not cut short.

  Gerunds are now in the list. All 56 user-visible strings across the five
  scripts were then read in full and checked for Spanish grammatical
  constructions rather than individual words: none remain.

  Fourth iteration of this check in two days. Each added the family the previous
  one lacked, and each was corrected by someone running the script and reading
  the screen.


### Fixed
- **Three more strings, and the reading found what the pattern could not.**
  The check added an hour earlier reported the scripts clean. Running
  `setup_pki.sh` showed `virtualenv: activado`, and reading every user-visible
  string end to end — sixty lines, five minutes — turned up two more:
  `Setup completo.` and `Total en registry:`.

  Each escaped for a different reason, and both were predicted. `activado` is a
  past participle, the shape an installer's progress messages take, and the word
  list had none of that family. `Total en registry` uses `en`, which is
  deliberately excluded because it occurs inside English words — the exact
  limitation recorded when this check was written.

  The participle family is now in the list. The `en` case cannot be fixed by a
  word list without producing false positives, and a check that flags correct
  text gets switched off.

  **Which is the point.** This check backs up reading; it does not replace it.
  Three iterations in two days each made the detector better and each left
  something visible on screen — the text under it is small enough to read in
  full, and that is what finally cleared it.


### Fixed
- **The check passed and the user still read Spanish.** Widening the language
  check to the repository root translated the docstrings and comments, and left
  the strings a person actually sees:

  ```
  discover.py --help  →  "Registrar dispositivos encontrados en la DB"
  ha_bridge.py --help →  "URL de Home Assistant (o env HA_URL)"
  setup_pki.sh        →  "ERROR: Repo no encontrado en ..."
  ```

  Found by running the scripts rather than by reading them. The main check
  misses these because they are short argument strings with at most one
  closed-class word — `Registrar dispositivos encontrados en la DB` has none at
  all — and it reported the repository clean while the first script an
  integrator runs answered in a language they may not read.

  This is the same mistake as the scope, one level down: a better detector,
  pointed at the wrong text. Comments and docstrings are what a maintainer
  reads; `--help` and `echo` are what a stranger reads.

  Ten strings translated, and a check scoped to what is printed — lines
  containing `help=`, `description=`, `echo "` or `print("`, in the five
  scripts a stranger executes. It immediately found one more the manual pass
  had missed.

  Verified by mutation.


### Fixed
- **The language check never looked at the repository root.** Its scope was
  `dosync/`, `tools/` and `spec/`, so the scripts a stranger actually runs were
  never scanned. `setup_pki.sh` — the first thing anyone executes on a new hub —
  answered `ERROR: openssl no encontrado. Instalar con:`. `gpio_adapter.py`,
  `discover.py`, `ha_bridge.py` and `ws_client.py` carried Spanish docstrings
  and `--help` text.

  Widened to include any file at the repository root. Twenty-nine lines
  translated across those five scripts plus the core and adapters: `auth.py`,
  `db.py`, `hub.py`, `mcp_server.py`, and four adapter modules.

  `examples/` stays out, as decided when this check was written: the demos
  narrate one deployment in its operator's own language, which is legitimate for
  a demo and not for a protocol.

  **Quoted evidence is now exempt, deliberately.** `README.md` reproduces a
  model's answer verbatim and `CHANGELOG.md` cites the exact lines each earlier
  version of this check let through. Translating a quotation would misrepresent
  what was said; translating the evidence would erase the record of what this
  check kept missing.

  Verified by mutation: restoring the Spanish in `setup_pki.sh` fails the
  check, which it did not before.


### Added
- **A device Home Assistant stops reporting is marked absent, with a date.**
  Import only ever added and updated, so a device removed from HA stayed in the
  registry for good and the hub kept trying to act on it. In production that
  shows as entries with `success_rate: 0.0` and dozens of attempts —
  indistinguishable from a device that is present and broken, which is a
  different problem with a different fix.

  **Marked, not deleted.** One unanswered call to Home Assistant would otherwise
  wipe half a registry, and that cannot be undone. A failed fetch raises before
  this code is reached, so absence is only ever recorded when HA answered and
  did not mention the device.

  It does not exclude the device from resolution. Quarantine already does that
  and means something stronger — a decision that a device must not take part.
  **Absence is an observation, not a decision.** A device that comes back has
  the mark cleared and says so in the log.

  Only devices the bridge owns are judged: an entry that does not start with
  `ha-` is not the bridge's to mark.

### Changed
- **`_fetch_states` is its own method.** It was four lines inside
  `import_devices`, and a test of the absence decision needs to control what
  Home Assistant returns. Code that cannot be tested is telling you something
  about its shape — the rule taken from a loop that shipped with a missing
  import three hours earlier.


### Added
- **`spec/CAPABILITY-TYPES.md` — what belongs in a `type`.** Participation has
  come from declared capability since 4 September, which made that field
  load-bearing while nothing described its contents. A manufacturer asking what
  to write had no answer, and "whatever you like" guarantees nothing matches.

  The rule: **a type names what the device measures or does, never the shape of
  the data.** `boolean`, `integer` and `float` say how a value is encoded and
  nothing about whether it detects motion, smoke or an open door. Measured: a
  particulate counter and a pressure gauge both declaring `number` made every
  numeric sensor in the industrial corpus qualify for any alert, and precision
  fell from 0.73 to 0.60.

  Aligned with Home Assistant's `device_class` where an equivalent exists,
  deliberately: the bridge reads those names verbatim, so any deployment with HA
  behind it produces them anyway, and a parallel vocabulary would mean two names
  for one thing inside a single hub.

  Unknown types are allowed and will not match an intent that does not ask for
  them — the same outcome as `boolean`, except they carry information a human or
  a later version can act on.

### Fixed
- **`TAG-VOCABULARY.md` described a mechanism the code no longer has.** It said
  tags determine which devices are relevant, which stopped being true on
  4 September. A specification claiming a mechanism the implementation lacks is
  worse than none: an integrator would curate tags to fix a resolution problem
  tags no longer cause.

- **`list_intent_classes` did not expose `resolution_sensors`.**
  `get_intent_class` did, so half the readers were blind to a field that
  existed — anything working from the list, including the dashboard and an
  agent over MCP, could not see which sensors answer an intent.


### Fixed
- **The import endpoint answered 500 on every request, and hid a second defect
  behind the first.** Two errors, one line apart:

  It walked `_adapters` calling `adapter.adapter_name()` — a property, so that
  tried to invoke a string. And the success path used `time.time()` where this
  module imports it as `_time`. The first error meant nothing ever reached the
  second.

  `_adapters` is keyed by adapter name, so the walk was unnecessary anyway.

  **1,123 tests passed over both.** Nothing exercised the route — the same gap
  that let the import loop ship with a missing import an hour earlier, and the
  aliased import is the same class of error wearing a different mask.

  The test that now covers it took three attempts, and the two failures are
  worth recording because each looked like success:

  With no bridge registered, the broken loop never iterated, so the defect was
  unreachable and the test passed. **A stub has to be registered for the code
  path to exist.**

  With auth in place, the request was rejected before the handler ran. A 401
  says nothing about code that never executed, so the test passed again.
  **`dependency_overrides` on `require_auth` is what makes the handler run.**

  Verified in both directions: the test fails with either defect restored and
  passes on the corrected code.


### Fixed
- **The import loop died on its first cycle: `time` was never imported.**
  Shipped an hour earlier, with 1,122 tests green, and it raised
  `NameError: name 'time' is not defined` sixty seconds after startup in
  production.

  The three tests guarding that loop all read `homeassistant.py` as text — that
  the loop exists, that failure is visible, that nothing can kill the hub — and
  all three passed on code that could not complete a single cycle. **Reading the
  source is not running it**, and this is the fifth silent failure of the week,
  committed while fixing one.

  A fourth test now executes a cycle against a stubbed `import_devices` that
  raises, and checks that the failure is recorded. Verified by mutation:
  removing the `time` import fails it, and leaves the other three passing.


### Fixed
- **The Home Assistant bridge imported once and never again.**
  `import_devices` existed, worked, and nothing called it: its only appearance
  outside its own definition was an example in the module docstring. Registering
  the bridge at startup wires it up to *execute* actions, and nothing ever asked
  it to *import*. The registry froze at whatever a manual invocation had once
  put there — add a sensor to Home Assistant and DoSync never sees it. Nothing
  fails and nothing says so.

  Found while trying to validate an unrelated change: three service restarts
  produced no import lines in the journal at all. Same shape as the state
  refresher, whose own docstring records it spending months not running behind a
  `log.debug`.

  Now a periodic loop (`DOSYNC_HA_IMPORT_INTERVAL`, 15 minutes by default), plus
  `POST /v1/bridges/homeassistant/import` for when waiting is not useful — a
  device was just added, a token was just replaced, or someone needs to know
  whether the bridge can reach HA without reading the journal.

  Periodic rather than at startup, deliberately: a hub that runs for weeks is
  the case that matters, and importing only at boot leaves it blind until the
  next restart.

  **Failure is loud and non-fatal.** Home Assistant unreachable or a token
  expired — both of which happened this week — must not stop a hub that also
  governs devices HA knows nothing about. But a silent failure is exactly how
  the expired token went unnoticed for days, so every failed cycle warns and the
  outcome is readable from `last_import` rather than only from the log.

  Known and not addressed here: import only adds and updates. A device removed
  from Home Assistant stays in the registry, and the hub keeps trying to act on
  it. Deleting automatically is worse — one unanswered call and half a registry
  is gone — so the answer is to mark absence, in a separate change.


### Fixed
- **The Home Assistant bridge stopped throwing away what a sensor measures.**
  Its mapping was by HA *domain*, so every `binary_sensor` arrived as `boolean`
  and every `sensor` as `float` — the shape of the reading, not its meaning. A
  motion detector, a door contact and a smoke alarm were indistinguishable, and
  once participation started coming from declared capability, the deployment's
  two HA binary sensors dropped out of every intent.

  Home Assistant knew all along: `device_class` is a published, bounded enum,
  and the bridge was already reading `attributes` for the friendly name and
  discarding the rest. It is now read verbatim rather than translated, so an
  unfamiliar class arrives as itself instead of being flattened — a class DoSync
  does not recognise still says more than a shape does, and nothing here needs
  updating when HA adds one.

  Verified: `binary_sensor` with `device_class: motion` now declares `motion`;
  a door declares `door`; one with no class keeps `boolean`; and a light's own
  state sensors are untouched, because a device class says nothing about whether
  a lamp is on.

- **Nineteen Spanish descriptions across four adapters, the sixth occurrence.**
  `"Estado"`, `"Encender"`, `"Bloqueado/desbloqueado"`, `"Brillo 0-100%"`. Short
  strings with no accents and no function words — the documented blind spot of
  the general detector, which is why they survived five rewrites of it.

  These are not internal comments. They are what an agent receives when it asks
  what a device does: a model reasoning in English was being handed
  `"Bloqueado/desbloqueado"` as the meaning of a lock's state.

  Guarded by a check scoped to adapter capability descriptions rather than a
  sixth general detector, since the strings live in bounded mapping tables.
  `sensor`, `temperatura`, `color` and `valor` are deliberately outside its
  vocabulary: they fired on correct English, and a guard that flags correct text
  gets switched off.


### Fixed
- **A device could qualify on a sensor and then score zero.** The gate started
  admitting devices for declaring a sensor an intent needs; the score still
  counted only tags, location, emergency and actuators. A thermometer declaring
  `temperature` passed the gate, scored 0.0 and never reached a plan — admitted
  and silently dropped, which is worse than exclusion, because `explain` said it
  was included.

  A sensor match now scores the same as an actuator match. A device that answers
  by detecting is not worth less than one that answers by acting.

### Decided
- **`ensure_safety` asks for actuators only, and that was checked rather than
  reasoned.** When the capability gate removed the deployment's PIR from the
  emergency plan, an expert panel concluded unanimously that a detector belongs
  there: an agent with actuators and no sensors has hands and no eyes.

  The operator ground truth disagrees, and it is the one criterion here not
  derived from the resolver's own tags. Written before the question came up, it
  lists sensors for `alert_anomaly` (four of five devices) and `report_status`
  (four of four), and none for `ensure_safety`, `control_access` or `notify`.
  Held consistently across five intents, that is a distinction and not an
  oversight: an emergency is for acting, an alert is for detecting.

  Adding sensors there measured worse — `ensure_safety` precision 0.75 → 0.706,
  tuned fixture 1.00 → 0.97 — so the reasoning lost to the measurement. The
  PIR's absence from emergency plans is correct; its presence before was an
  artifact of the tag `emergency`.


### Changed
- **Participation is decided by declared capability, not by curated tags.**
  First step of the resolver redesign the Phase 1 measurements called for.

  The gate used to read: if the intent asks only for specific tags and the
  device carries none, exclude it. That excluded a lock declaring `lock` and
  `unlock` from `control_access` because it lacked the tag `lock` — a tag the
  capability already implies. Its tags were `access` and `security`, which is
  what anyone would write for a lock.

  The rule now: a device takes part if it declares an actuator or a sensor the
  intent needs. Both are facts the device states about itself, which a third
  party can check. A tag is a decision somebody made about a deployment.

  **Measured against the operator ground truth** — written from what the
  deployment's owner wants rather than from the tags the resolver reads, which
  is the one baseline a resolver change cannot invalidate:

  | | before | after |
  |---|---|---|
  | precision | 0.514 | **0.667** |
  | recall | 1.00 | 0.88 |

  The corpora were expected to fall, since they measure agreement with tags.
  They rose instead — industrial 0.64 → 0.66, clinical 0.61 → 0.65, tuned
  fixture unchanged at 1.00 — which says the tags were costing accuracy by
  their own standard.

  **The recall loss is the finding.** Three devices dropped out, and production
  shows why: sensor types are mostly shapes rather than meanings. Fourteen
  devices declare `boolean`, eleven `integer`, ten `float`. Only three declare
  something interpretable, and one of those calls itself `motion_detected`
  where the intent asks for `motion` — the exact `temp` versus `temperature`
  limit documented yesterday, appearing in production the day after.

  **The scoring gate was not enough, and finding that out is the point.**
  Changing it achieved nothing on its own: an inverted tag index upstream had
  already decided who would be scored. The lock that motivated the redesign
  passed the new gate and still never reached a plan, because it was never a
  candidate. Verified directly — gate says include, plan comes back empty.

  Candidate selection now admits a device that declares a capability the intent
  needs, tags or not. The tag index remains as an accelerator for the devices
  that do carry tags; it is no longer the boundary of who gets considered.

  That is where most of the gain came from:

  | | tags decide | gate only | gate + candidates |
  |---|---|---|---|
  | industrial | 0.64 | 0.66 | **0.85** |
  | clinical | 0.61 | 0.65 | **0.83** |
  | operator precision | 0.514 | 0.667 | 0.645 |

  The operator precision is lower with the full change than with the gate alone,
  and that number is the honest one: 0.667 was reached partly by the tag filter
  still excluding devices upstream.

  The exclusion message changed with the rule. It used to say "required
  specific tags […] not in device tags […]", which was true then and would be a
  lie now: an operator told to fix the tags would edit a field that no longer
  gates anything. It now names what the device declares.


### Added
- **An intent can declare which sensors answer it.** Until now a class could say
  what must be *acted on* and not what must be *detected*, and `alert_anomaly`
  carried the tag `sensor` to make a motion detector and a thermometer resolve
  at all — a curated label standing in for a missing field, which is the
  reviewers' tag-curation critique in miniature.

  `resolution_sensors` is a new column with an additive migration. **Absent
  means empty, never wildcard**: a hub upgrading from a database without the
  column must not silently widen every intent.

  What it unblocks, measured with the Phase 1 tools. A capability gate — one
  that admits a device for declaring the actuator or sensor an intent needs,
  rather than for carrying a curated tag — used to improve the unseen domains
  and break the tuned fixture, because it could only see actuators:

  | | before | after |
  |---|---|---|
  | industrial | 0.69 | **0.66** |
  | clinical | 0.68 | **0.65** |
  | tuned fixture | 0.93 | **1.00** |

  The fixture is the point: `alert_anomaly` fell to 0.67 there because two
  sensors with no actuators were dropped. It no longer does.

  Two findings from the measurement, both recorded in tests:

  **`number` is a shape, not a meaning.** A particulate counter and a pressure
  gauge both report it. Including it made every numeric sensor in the industrial
  corpus qualify for any alert and precision fell from 0.73 to 0.60. A label
  that fits everything selects nothing — the same reason the tag vocabulary
  keeps failing.

  **Matching is exact, and that is a known limit.** A device calling its reading
  `temp` where the intent asks for `temperature` will not match: the tags'
  failure in a new field. Left exact rather than inventing a synonym table,
  because this project has rewritten five such lists and each had holes.


### Changed
- **Quarantine moved to the resolvers, and the import cycle is gone.**
  `is_quarantined` reads a manifest and decides whether the device may take part
  in an intent — a resolver question, and the resolvers were calling it three
  times to the hub's one. Its own docstring says the flag is deployment state
  rather than a capability.

  Leaving it in `hub.py` when the resolvers moved had forced a lazy import to
  avoid a cycle. That debt was declared in the previous commit and is paid here,
  separately, so that neither change hides inside the other.

  `resolvers.py` now imports nothing from `hub.py` at all. The dependency runs
  one way: a resolver reads the registry, the registry knows nothing about
  resolvers.

  `QUARANTINE_KEY`, `is_quarantined` and `quarantine_reason` are re-exported
  from `dosync.hub`, where `server.py` and three test modules look for them.


### Changed
- **The resolvers moved out of `hub.py`.** Four classes in an inheritance chain
  plus the `ScoreBreakdown` they produce — 890 lines — are now
  `dosync/resolvers.py`. They had to move together; there is no seam between
  `BaseResolver`, `CapabilityMatchingResolver` and `StateAwareResolver`.

  All five re-exported from `dosync.hub`, and runtime substitution is preserved:
  `server.py` replaces `hub.resolver` with an `ExternalResolver` at startup and
  several tests replace `resolve` outright. A test pins that.

  `hub.py`: 2,913 → 1,990 lines. Four of eleven responsibilities extracted, and
  the module is now 46% of the 3,710 it began at.

  This is the code Phase 1 measured and Phase 3 will redesign. Extracting it is
  what makes rewriting it possible without dragging the registry, the executor
  and the orchestration along.

  Two traps worth recording. `hub.py` imports this module, so the one place that
  needs `is_quarantined` imports it inside the call — a module-level import
  would close the cycle. And the first attempt at that indirection replaced the
  call inside the wrapper with the wrapper's own name: the function called
  itself and fifty-one tests died of recursion. Blind text replacement does not
  respect scope.


### Fixed
- **Fifteen more lines of Spanish, and the fifth rewrite of the guard.** Found
  while inventorying `DoSyncHub`, not by the check: `execute_phased` opened with
  *"Ejecuta un PhasedActionPlan: cada fase en paralelo"*, and the detector let it
  through because the only word it recognised was `un`.

  Each of the previous four fixes added entries to a list, and each was defeated
  by Spanish that used words the list happened not to contain. The list is now
  the **closed word class** itself — articles, prepositions, conjunctions,
  demonstratives, quantifiers, the copula. These are the words a language cannot
  do without, unlike vocabulary, which is why a vocabulary list keeps losing.

  It immediately found fourteen more lines across seven modules that four
  previous versions had passed, including the auth module's key-management
  docstrings and the WebSocket manager in `server.py`.

  Verified by reintroducing the exact line that defeated the previous four: the
  check now fails on it.


### Changed
- **Checkpoint administration joined the audit log.** The 2 September extraction
  took `AuditLog` out of `hub.py` and left its administration behind: four
  methods on `DoSyncHub` — scheduling, writing, exporting and archiving
  checkpoints — that touch nothing but the chain, the database and their own
  bookkeeping. One responsibility on two sides of a module boundary.

  They are now `CheckpointKeeper` in `dosync/audit.py`, along with the two
  module-level functions they call. `DoSyncHub` keeps `write_checkpoint`,
  `maybe_archive` and `start_checkpoint_scheduler` as delegating methods,
  because `server.py` and the audit tests call them on the hub.

  Two things the tests caught that a reading would not have:

  The hub's checkpoint bookkeeping is exposed as **properties** rather than
  copied. Copying would have left two values where the tests read one, and only
  one of them updated.

  And a test asserts the default interval `"86400"` appears in the source of
  `start_checkpoint_scheduler`, because an implementer looking for the default
  looks at the method they call. Delegating the body hid it one level down; the
  docstring puts it back.

  `hub.py`: 3,204 → 2,913 lines. Three of eleven responsibilities extracted.


### Changed
- **Execution timing and device health moved out of `hub.py`.** Second of the
  Phase 2 extractions. `_TimedExecutor` and `DeviceHealth` are now
  `dosync/execution.py`, re-exported from `dosync.hub` so that
  `adapters/__init__.py` and three test modules import them unchanged. Both
  classes are byte-identical to what they replaced.

  `hub.py` is down from 3,710 lines to 3,204 across the two extractions, and
  from five responsibilities to three.

  The first attempt at this move failed in a way worth recording: taking a line
  range from `_TimedExecutor` to `DoSyncHub` swept up two module-level functions
  that happened to sit between the classes — `checkpoint_export_mode` and
  `_assurance_is_regulated` — and fourteen tests failed, because callers import
  those from `dosync.hub`. Line ranges are a blunt instrument; what belongs
  together conceptually is not always contiguous. Both functions are back where
  they were, and a test now says so.


### Changed
- **The audit log lives in its own module.** `hub.py` held five
  responsibilities in 3,710 lines — the capability registry, four resolvers, the
  audit log, a timed executor and the device-health monitor — and none could be
  touched without risk to the other four. The resolver redesign that the Phase 1
  measurements call for is not safe until those are separated, so this is the
  first of several moves.

  `AuditLog` is now `dosync/audit.py`, re-exported from `dosync.hub` so that
  every existing import keeps working. Nothing about the behaviour changed:
  the chaining, the persistence callback, the head checkpoint and the
  verification are the code that shipped in 0.6.3.

  One detail worth naming because it nearly slipped: the extracted module logs
  to `dosync.hub`, not `dosync.audit`. An operator filtering on the old name
  would otherwise have stopped seeing audit warnings the day the file moved —
  a behaviour change hiding inside a move that promised none.


### Added
- **The MCP server can be reached over the network, not only as a subprocess.**
  `stdio` assumes the client can start the server itself, which means they share
  a machine and a filesystem. That held while the only deployment was one
  person's laptop. It fails for every real one: a hub in a container, on a Pi
  across the room, or under a supervisor is not where the agent is.

  `DOSYNC_MCP_TRANSPORT=http` serves the same tools from the same server object
  over Streamable HTTP — a transport the pinned SDK already ships, so nothing
  about the protocol changed. An agent reaching a device this way goes through
  the hub's REST API exactly as `curl` does, and a test asserts the MCP server
  never imports the hub or the executor directly: policies and the audit chain
  apply to an agent as they do to any other caller.

  **It refuses to start over HTTP without `DOSYNC_TOKEN`.** Over stdio the
  operating system is the boundary — whoever can start the process is already on
  the machine. A port has none, and on a host network it is reachable by every
  device on the LAN. The token is compared with `hmac.compare_digest`: `!=` on
  strings stops at the first differing byte, which leaks the matching prefix
  length through response time and is enough, on a LAN with repeated
  measurements, to reconstruct a token. Idle sessions are released after 15
  minutes, because a client that disconnects without closing otherwise leaves
  its session in memory for as long as the process runs.

  Both defaults say that opening a port is a decision rather than a consequence
  of installing: the transport is `stdio` and the host is loopback unless asked
  otherwise.

### Fixed
- **The same server introduced itself differently over each transport.** The
  Streamable HTTP session manager builds its initialization options from the
  `Server` object and never sees what a transport constructs, so the version was
  reported as DoSync's over stdio and as the MCP SDK's own package version over
  HTTP. Declared on the server itself, where both read it.

- **`/mcp` answered with a 307 redirect to `/mcp/`.** An HTTP client following a
  redirect is not required to resend the `Authorization` header or the POST
  body, so a correctly configured client would have arrived unauthenticated at a
  URL it never chose. Both spellings now reach the same handler.


### Fixed
- **Forty-eight more lines of Spanish in the core, and the third rewrite of the
  guard that kept missing them.** Found while checking what the Home Assistant
  bridge looks like to a first-time reader: its module docstring opened with
  *"Conecta DoSync con Home Assistant via su API REST local"* — unmistakably
  Spanish, and invisible to a check that had already been strengthened twice.

  Each previous fix added entries to a list. Accents missed unaccented prose; a
  content-word list then missed a sentence whose only Spanish is `con` and `su`.
  A list will always have holes. The guard now matches **function words** —
  `el`, `la`, `del`, `con`, `su`, `que` — which are the part of a language a
  writer cannot avoid, two on a line, whole words only. It also rejects Spanish
  docstring section headers (`Uso:`, `Requiere:`, `Ejemplo:`), which is where a
  half-translated file leaves its clearest trace.

  It found forty-eight lines across twelve modules, including the security PKI
  header, the auth key-handling notes and three lines in the Home Assistant
  bridge itself.


## [0.6.3] — 2026-08-29

Everything here came from connecting an agent to a hub for the first time, on a
machine that had never run either.

The MCP server could not start at all against the SDK a fresh install receives.
The README had said "MCP" a dozen times without ever explaining how to connect
one. And the language guard, which matches accented characters, had let an
unaccented Spanish warning reach an operator — the second time that happened,
because the first was fixed by hand without strengthening the guard.


### Fixed
- **The MCP server could not start against the SDK a fresh install gets.** The
  2.x SDK removed `Server.list_tools()`, which `dosync/mcp_server.py` decorates
  at import time, so `python -m dosync.mcp_server` died with
  `AttributeError: 'Server' object has no attribute 'list_tools'`. Found while
  wiring an agent to a hub on a clean Windows install, which installed 2.1.1
  because the project declared `mcp>=1.0.0` — a floor with no ceiling, correct
  the day it was written and wrong from the moment 2.0 shipped. The same shape
  as the plain `uvicorn` pin that left the hub with no WebSocket library.

  Capped at `<2.0`, and the server now checks before decorating: a cap does
  nothing for an operator who already has 2.x installed, and an AttributeError
  from inside a module they never opened is a true statement about the wrong
  thing. Porting to the 2.x SDK is work to schedule, not a configuration
  problem, and saying so is more useful than a stack trace.


## [0.6.2] — 2026-08-29

One fix, found running the first semantic intent from a clean Windows install:
JSON responses did not declare their charset, so PowerShell 5.1 fell back to
Latin-1 and mangled every non-ASCII byte the hub sent. The tool this project's
own Windows instructions recommend was the one showing broken text.


### Fixed
- **JSON responses did not declare their charset, and Windows clients mangled
  every non-ASCII byte.** An operator running the first intent from a clean
  Windows install read `read-only status query â device has no sensors to read`
  where an em dash belonged.

  JSON is UTF-8 by definition, so FastAPI omits the charset — correct, and
  useless for Windows PowerShell 5.1, which falls back to Latin-1 when a
  response does not declare one. The README documents `Invoke-RestMethod` as
  the way to call this API from Windows, so the tool this project recommends
  was the one showing broken text, and every accented character in a device
  name would arrive the same way.

  Being right about the specification while a reader gets mojibake is a kind of
  correctness this project has already decided is not worth much.


## [0.6.1] — 2026-08-29

Two fixes, both found by installing 0.6.0 on a machine that had never run it —
the test that should have preceded the release rather than followed it.

SSDP discovery raised `NotImplementedError` on Windows and took the whole scan
down with a 500, because the handler written to absorb a failing discoverer
called a logger that module does not define. And an action that failed came
back with an empty reason, found while turning real bulbs green from that same
clean install.


### Fixed
- **An action that failed reported `"error": ""`.** Found controlling real
  bulbs from a clean Windows install: two of three returned
  `success: false` with an empty reason, and the log line ended at the colon.
  `pywizlight` raises exceptions whose `str()` is empty — a bulb powered off at
  the wall produces one — and six adapters did `error=str(e)`, so the hub
  reported that an action had failed and said nothing else.

  A shared `failure_reason()` now names the exception type when it carries no
  text. A type is not a diagnosis, but a blank field is strictly worse: the
  type at least says where to look. Applied across all six adapters rather than
  patched in one, with a test that parses each adapter and rejects a bare
  exception in the error field — the same class of failure as the verification
  panel swallowing `URLError`, three days apart.


### Fixed
- **SSDP discovery raised `NotImplementedError` on Windows, and the handler
  that should have absorbed it raised `NameError`.** Both found on a clean
  install of 0.6.0, minutes after publishing it.

  The first is the same bug twice. `sock_recvfrom` worked on stock asyncio and
  failed on uvloop, which `uvicorn[standard]` installs; the fix for that,
  `add_reader`, worked on both and failed on Windows, whose ProactorEventLoop
  has no reader registration for sockets. Each fix worked on the loop it was
  written against. SSDP now uses `create_datagram_endpoint`, which is defined
  on `BaseEventLoop` — inherited by all three — rather than on the abstract
  base where the other two are stubs that raise.

- **The scan called a logger that `server.py` does not define.** Three
  `log.warning(...)`/`log.info(...)` calls inside `except` blocks, in a module
  where every other line uses `logging.getLogger("dosync.server")`. A
  discoverer failing therefore raised `NameError` *from the error handler*,
  turning a failure the code was written to absorb into a 500 that took the
  whole scan down.

  Two were added the day before; the third had been latent for longer and was
  never reached because no discoverer had failed in production until Windows.
  A test now rejects any bare `log.` in that endpoint — it found the third one.


## [0.6.0] — 2026-08-27

Seventeen commits, and almost all of them came from installing the project on a
machine that had never run it and using it as a stranger would. The protocol
needed no change; what needed changing was what the system said about itself.

Three of these were the same failure in different places — the hub asserting an
outcome it had never measured. A scan reporting a transport as searched when
uvloop had made it fail instantly; a drafted adapter declared unreachable over
MQTT after three HTTP requests to an empty string; a verification panel that
silently swallowed the reason a request failed. The project has a rule about
not claiming what was not measured, and the interesting part is that it kept
being broken by the code written to enforce it.


### Security
- **A live Home Assistant token shipped in `dosync.service` for three months.**
  Issued May 2026 and valid until 2036, in a unit file at the root of a public
  repository — anyone who cloned the project received a working credential for
  one person's Home Assistant. Found only because a Windows persistence test
  happened to open the file. The token has been revoked and removed, and the
  unit now documents keeping secrets in an untracked drop-in instead.

  `.service` files were already scanned by the operator-data guard — that
  extension was added deliberately after units carrying `/home/<user>` slipped
  through. But the checks looked for addresses, paths, room names and device
  identifiers. Nobody had asked whether a file contained a *secret*, so the
  guard written for exactly this class of leak looked straight past it. It now
  detects JWTs, cloud provider keys and private key blocks, with placeholders
  exempt, and a second test rejects any non-placeholder secret in the shipped
  unit. Both were confirmed to fail against the real token before being kept.

### Added
- **How to keep the hub running, for Linux and Windows.** The project shipped a
  systemd unit at its root for months while no user document mentioned it, and
  this page referred to *"your service"* as though the reader already had one —
  the reference deployment runs under systemd only because its operator wrote
  the unit himself. It surfaced while testing Windows, which was never the
  special case: it was where the omission became visible.

  DoSync implements supervision on no platform; it delegates, to systemd or to
  the task scheduler. Both paths are documented, and the Windows one was
  verified on Windows 11 ARM64 in a virtual machine rather than written from
  memory — including the failure it makes obvious: a scheduled task does not
  inherit your environment, so without `DOSYNC_DB` the hub starts perfectly
  against a different database, reports `devices: 0`, and looks like the
  inventory was lost.


### Added
- **A manifest records who described the device and what was checked.** A
  manifest states what a device can do. When a language model drafted that
  statement from an announcement it interpreted, and most of it was never tried
  against the hardware, those are facts about the claim — not about the file
  carrying it. They lived in a YAML comment, which the parser discards on load
  and any edit removes, so the hub could not tell `cancel_job` written by a
  model and tried by nobody from the same action written by an engineer who
  tested it.

  Declarative adapters may now carry a `provenance:` block, which the loader
  keeps on the manifest; `dosync-manage draft-adapter` writes it alongside the
  human-readable header, stating the same facts twice so a reader can see if
  one of them was quietly edited. The dashboard marks such a device, and the
  marker names which actions were checked against the device and which were
  not.

  **Descriptive only.** A drafted adapter is not less authorised than a
  hand-written one — it is differently attested, and what to do about that is
  the operator's judgement. A test asserts that no module branches on
  provenance: a hub that refused actions because a model wrote their
  description would be deciding on evidence it cannot evaluate, and the step
  after that is trusting some models more than others. Absence stays the honest
  default: a file that claims nothing about itself has nothing asserted about
  it.


### Fixed
- **The reason a request failed vanished from the verification panel.**
  `URLError: <urlopen error [Errno 111] Connection refused>` was rendered into
  `innerHTML` unescaped, so the browser read `<urlopen error …>` as an unknown
  element and dropped it. The operator saw `no answer — URLError:` with the
  cause silently removed — the panel built to stop a draft asserting unmeasured
  things was hiding what it had measured.

  Everything that panel renders comes from a file the operator pasted or from a
  device's own reply, and neither is ours to trust: the same path would have
  run an injected script element out of a draft just as willingly. The URL,
  method, status, action, reason and transport are all escaped now, and a
  failure whose exception carries no text says so instead of trailing off after
  a dash.


### Fixed
- **An MQTT draft was probed over HTTP, and the hub then reported MQTT as
  unreachable without having spoken it once.** Found the first time a real
  MQTT draft went through the dashboard check. Its `publish` actions carry no
  `request`, so the method defaulted to `GET`; an MQTT transport has no
  `base_url`, so the URL was the empty string. The hub issued three requests
  to `''`, reported `ValueError: unknown url type`, and concluded that *"this
  draft assumes mqtt and the device is not speaking it"* — a claim about a
  transport it had never used.

  That is the same failure this project has already fixed in the scan, in
  simulation reporting and in the audit: asserting an outcome that was never
  measured. What a draft can be tried with now follows from its transport
  rather than from a default that only makes sense for one of them, and a
  transport is only called unreachable when something was actually tried.

  The same three actions were also listed as verifiable and untestable
  simultaneously. Every declared entry now lands in exactly one list, and a
  test asserts both that the sets do not overlap and that together they
  account for everything the draft declares.


### Added
- **A drafted adapter can be checked from the dashboard before it is saved.**
  Until now the only way to find out whether a draft matched the device was to
  install it and watch. A model given an empty announcement wrote a confident
  adapter for an unrelated protocol; given the vendor's own announcement it
  wrote an honest one — right manufacturer, `# UNVERIFIED` markers, candid
  comments about what it could not determine — whose endpoints were still
  invented. Both files read as plausible. The printer refused the connection on
  every path in both.

  The three outcomes are kept distinct, because they mean different things:
  nothing answering says the *transport* is wrong, not a route; a draft whose
  every request changes something cannot be judged either way and is not
  reported as success; and a partial pass is stated as the count it is.

  What could not be tried is shown alongside what was, with the reason. A
  `POST cancel_job` on a printer that may be printing is precisely what must
  not be run to find out whether it exists — so it stays unverified by design,
  and a verdict that hid it would read as coverage it never had.

  Describing a device now hands off to this check rather than mentioning it:
  the step existing and the operator knowing it exists at the moment they need
  it are different things.


### Added
- **`POST /v1/adapters/verify` — a drafted adapter is tried against the real
  device before anyone relies on it.** A draft cannot be judged by reading it.
  Given an empty announcement, a model wrote a confident adapter for an
  unrelated protocol; given the vendor's announcement it wrote an honest one
  whose endpoints were still invented, and marked `# UNVERIFIED`. Both files
  look correct. Four `GET`s told the difference in under a second: the printer
  returned no response at all on every path, on every port.

  `GET`, `HEAD` and `OPTIONS` only, and only the requests the draft itself
  declares — this never probes for a device's real API and never proposes a
  replacement, which would be guessing on the operator's behalf and would need
  per-vendor knowledge to do. A draft where nothing answers is reported as
  `transport_unreachable` rather than as a failed check, because "the whole
  transport is wrong" and "one route is wrong" are different problems.

### Fixed
- **Verification checked `actions` and ignored `sensors`, so a real draft was
  verified with zero requests.** Asked to prefer read-only endpoints, a model
  put its single `GET` under `sensors` — where a sensor belongs. Nothing was
  tested and the draft reached the operator with no objection raised. What
  makes a request safe to try is its method, not the section it sits in.

  Everything that cannot be tried is now returned too, with the reason: a
  `POST` that changes the device, an MQTT publish whose side effect *is* the
  send. A draft whose untested half is invisible is the problem this exists to
  solve.


### Fixed
- **Adoption discarded what the device announced about itself.** A real 3D
  printer announced `NT: urn:bambulab-com:device:3dprinter:1` over SSDP — the
  vendor naming itself, the most authoritative statement a device makes about
  its own identity. The discoverer captured it, along with the model, firmware
  and description document; adoption persisted only the address and service
  type, because `CapabilityManifest` had nowhere to put the rest.

  The consequence surfaced the first time the drafting flow was used for real:
  the description handed to a model read `"announcement": {}`, and the model
  filled the gap with the OctoPrint example shipped alongside it as a format
  reference. Every endpoint it produced returned HTTP 000 — that printer has no
  HTTP server at all. The hub had captured the vendor's name and thrown it away
  before asking anyone what the device was.

  Manifests now carry `discovery_evidence`, the announcement kept verbatim, and
  the scan result and the dashboard forward it through adoption. It is stored
  and never interpreted: a test asserts no module branches on a vendor name,
  because keeping the raw datum must not become the first step towards the
  catalogue of vendors this project decided not to be.

- **`to_dict()` dropped `adapter_config` for devices with no adapter** — which
  is exactly the device that still needs describing. The address and service
  type recorded at adoption vanished from every serialised form. The describe
  endpoint had been patched to read the object instead; the dict was still
  lying to every other caller.


### Fixed
- **SSDP discovery was completely broken in production while 1045 tests
  passed.** `uvicorn[standard]` — added days earlier to fix WebSocket support
  — installs uvloop, and uvloop *declares* `loop.sock_recvfrom` but raises
  `NotImplementedError` when it is called. `hasattr` reported the method as
  present, the test suite ran on the stock asyncio loop where it works, and on
  the reference deployment every SSDP scan failed instantly on both ports for
  days. A 3D printer announcing itself twice a minute was invisible.

  Replaced with `add_reader` plus a non-blocking `recvfrom`, which both loops
  support. Checking that an attribute exists is not checking that calling it
  works, so there is now a test that runs the real listen path on uvloop —
  the loop the hub actually runs on — and skips only where uvloop is absent.

- **And the scan reported that transport as one it had SEARCHED.**
  `asyncio.gather(return_exceptions=True)` turned two `NotImplementedError`s
  into an empty list, indistinguishable from having listened and heard
  nothing. A total failure now raises instead. A discoverer or adapter that
  raises is also recorded in `skipped` with the reason: previously it fell
  through and appeared in neither list, leaving a reader unable to tell it had
  been attempted at all.


### Documented
- **`pipx inject dosync <package>` for optional dependencies installed after
  the hub, framed as a general pattern rather than a per-vendor fix.** A
  vendor library installed with plain `pip install` after `pipx install
  dosync` lands in the wrong environment — `pipx` isolates the hub in its own
  venv, and the failure is silent, since the hub cannot distinguish "not
  installed" from "installed somewhere else". Found reinstalling on Windows.

  Framed deliberately without naming any single vendor's product as the
  worked example: this project already had to walk back a reference adapter
  that nagged every hub to install a vendor library regardless of whether the
  operator owned that hardware, and documenting the fix around one vendor
  again would reintroduce the same bias from the other direction. A test
  checks the explanation names no domestic-appliance vendor.

### Fixed
- **mDNS discovery searched for `_workstation._tcp`, which identifies a
  general-purpose computer, never a controllable device.** On a real network
  it offered a production Raspberry Pi — running its own separate DoSync hub,
  with its own audit chain and registered devices — as a discovery result to
  adopt from a completely unrelated hub. `_is_this_host` only filters the
  machine doing the scanning; it was never meant to filter every other piece
  of infrastructure on the network that happens to run mDNS, and it could not
  have. Removed from the active search entirely rather than filtered after
  the fact: a service type that structurally cannot identify a controllable
  device should not be searched for as though it might.
- **The hub did not recognise devices it already had.** The scan marked a
  finding as registered by comparing `device_id`, and a discovery id is not an
  inventory id: the transport fabricates the first — `wiz-auto-192-168-100-33` —
  while the second is what the operator chose to call the thing, which this
  project defends elsewhere as the right way round. So a bulb registered for
  months under a name its owner picked came back as a new device, was offered
  for adoption, and was adopted. The reference deployment ended with eleven WiZ
  entries for ten lamps.

  The address that would have revealed it sat in `adapter_config` from the
  original registration. The hub had the datum and never looked at it.

  It now **reports** the match — *a device you named X is registered at this
  same address* — and still does not decide. No merging: addresses move with
  DHCP, and a hub concluding identity from one would eventually fuse two
  different devices, which is worse than duplicating, because a duplicate is
  visible and a fusion is not. The person recognises the name they chose; that
  is what settles it, and it is what they were never shown.

  Correlation is on the address rather than the adapter, so the same device
  found over a different transport still matches — the general case of which
  the duplicate bulb is one example.

- **A discovered device's identity may not be derived from its address**, and
  the rule is now in the discoverer contract where someone writing their own
  will read it. It is not a new constraint: BLE already keyed on the device MAC,
  SSDP on the serial in a `USN`, mDNS on the announced service name. WiZ built
  its id from the IP and was the only one, which is exactly where the duplicate
  appeared.

  Where a stable identity comes from is the transport's business and only the
  transport knows it; what the protocol requires is that it survive the device
  moving. A test now checks every discoverer rather than the one that broke it —
  a rule that lives only in the head of whoever applied it is what this project
  turns into a test every other time.

  Identifiers already in a registry are untouched: this names devices discovered
  from here on, and nobody wakes up to new identifiers because the scheme
  improved.

- **A commissionable device is declared as one.** Four `_matterc._udp` findings
  were offered as ordinary adoptions and adopted. A commissionable device is
  announcing that *nobody has paired it yet* — on a shared network or in a
  building it may not be the operator's at all. Not hidden, said.


### Fixed
- **The hub offered itself as a device, three times.** A host announces
  `_workstation._tcp` from every interface it holds — loopback, the LAN, a
  docker bridge — and each announcement carries a different MAC in its name, so
  keying on identity kept all three. Filtering loopback was not enough: two of
  them arrived on routable addresses. An operator scanning the reference
  deployment was asked to adopt the hub three times before reaching a real
  device.

  Address and hostname together now, because a hub does not always resolve the
  address of a bridge interface it holds, and both discoverers use the same
  decision.

- **The drafting prompt was teaching the tag antipattern it exists to prevent.**
  `TAG-VOCABULARY.md` has a *Deprecated tags* table laid out identically to the
  category tables, and scraping the whole file swept it in — so a model
  describing a device was handed `climate`, `door-lock` and `smart-plug` as
  vocabulary. Two of those three are tags this project removed from its own
  deployment, and one of them, `smart-plug` on a bulb, is the example the
  Concepts article uses to explain why the antipattern costs something.

  Found by reading the text the button produced. Every test passed: they checked
  that the vocabulary was present, not that it was the right vocabulary.

- **A failed clipboard copy would have been reported as success.** The API needs
  a secure context — HTTPS or localhost — and a hub reached at
  `http://<lan-address>` is neither. It worked on the reference deployment, so
  this is latent rather than observed; an empty `catch` followed by *"Copied to
  your clipboard"* is the system asserting something it decided not to check.

### Changed
- **The description opens with the device instead of the format.** It runs to
  249 lines, and whoever reads it — a person or a model — should see what was
  actually found before the schema and three example files.

- **The description came out empty for exactly the devices it exists for.**
  `CapabilityManifest.to_dict()` carries `adapter_config` only when an adapter
  is declared, and a device with no adapter is the case being described — so the
  address and service type recorded at adoption vanished on the way out. The
  reference deployment's 3D printer produced a description whose evidence block
  was entirely blank: no address, no service type, nothing announced. Anyone
  reading it could not have located the device, let alone described it.

- **The dashboard button returned a JSON parse error.** The description is plain
  text; the page's `api()` helper always parses JSON, and asking it not to by
  passing a fourth argument it does not accept produced `Unexpected token 'Y'` —
  the first word of the description — on the first press. The endpoint had been
  tested with curl and the button had not.

### Added
- **A discovered device can now be described, and the description is reachable
  from where the problem shows.** A scan reports an address and a service type;
  DoSync resolves over declared capabilities and nobody has declared any, so an
  adopted device stays visible and inert. The hub already knew — it reports
  those devices at every start and marks them in the dashboard — and offered no
  next step.

  `GET /v1/devices/{id}/describe` returns **plain text**: what the hub observed,
  the normative tag vocabulary, the adapter format with three shipped examples,
  and where the resulting file goes. It sends nothing anywhere. Whoever holds it
  decides where it goes — an assistant they already use, a model their
  organisation permits, or an engineer.

  **That is not a limitation, it is the point.** In a plant, a hospital or a
  managed building, sending the topology of a network to an outside service is
  frequently prohibited and often impossible, and a feature that only worked by
  calling out would exclude precisely the deployments this protocol is for. The
  hub still does not know that language models exist.

  Reachable three ways, all giving the same text: the dashboard offers it on the
  card of any device it cannot act on; `dosync-manage draft-adapter <id>` prints
  it, with `--send` as an opt-in for an operator who has a local model; and
  `dosync_describe_device` over MCP, for an agent already connected to the hub.

- **MCP gained discovery and adoption.** The protocol's central case is an agent
  connected to a hub, and of the five tools it exposed, none could scan, see
  what was found, or adopt it — the first draft of this feature asked the
  operator to copy a prompt by hand and paste it into that same agent.
  `dosync_discover_devices` reports findings along with which transports were
  searched and which were skipped; `dosync_adopt_device` registers one by a name
  the operator chooses.

  The hub does not call a model in any of these paths. It exposes evidence and
  receives a proposal; the operator saves and approves the file, and that file
  goes through change review like any other change.

  **The prompt is a text file** — `dosync/templates/adapter-draft-prompt.md` —
  rather than a string in a module: it is the most reviewable artefact of the
  feature, someone who distrusts a model describing their hardware wants to read
  what it is asked before deciding, and a manufacturer can adapt it for their
  products without forking anything. A test checks it presumes no domain, since
  that was asked explicitly and this project does not take a property on trust
  when it can be measured.

### Removed
- **`ROADMAP.md`, which said the current release was v0.3 three months after
  v0.5.0 shipped.** It is the document a stranger opens to find out whether
  anything is happening here, and it answered wrongly — in a project whose
  entire argument is that a system must not assert things that are not so.

  Deleted rather than updated, because the failure was structural: a
  hand-maintained list of releases drifts the moment attention goes elsewhere,
  and the release history already lives in this file, where it cannot. What does
  not age moved to `docs/VISION.md`: the FamilyOS context, the explicit list of
  what the project will *not* do, and the guarantee that answers anyone deciding
  whether to build on this — DoSync stays an independent open protocol whatever
  becomes of FamilyOS.

  Three of the four "open questions" it carried had been answered since June —
  arbitration between simultaneous intents, the plugin model, mid-execution
  restarts — and copying them across would have moved stale text into a new
  file. The ones that remain are stated as they actually stand.

### Changed
- **The principles of the project existed twice, and had drifted 265 lines
  apart.** `DESIGN-PRINCIPLES.md` and `docs/DESIGN-PRINCIPLES.md` were both live
  for three months — the first created 3 June and edited through 12 August, the
  second created 20 May and edited through 31 July. Neither was a stale copy:
  the root held the founding principle (*the intelligence lives in the mind, not
  the body*) and the newest safety decision; `docs/` held the rules on adapters,
  optional dependencies and how to write a test — one of which was consulted
  this week to decide that a discovery library belongs in the core install. The
  code referenced the copy without the safety decision.

  Merged into one document in the root, section by section rather than
  concatenated, with every section from both preserved. A project whose reason
  for existing is that a system must not say two different things about itself
  cannot keep two versions of its own principles.

- **The repository root said nine things were worth opening first.** A file in
  the root is a claim on a stranger's attention, and four of those claims were
  false. `MULTIHUB-PHASE-A-DESIGN.md` had zero inbound links; `COMPATIBILITY.md`
  is for integrators; and `TUTORIAL.md` — the name a stranger opens first —
  builds a device that speaks the protocol and asks for Docker in step 1, while
  the README mentioned it once on line 135, after the list of people the project
  is *not* for.

  The root now holds what GitHub surfaces plus two declared exceptions, the
  tutorial is `docs/DEVICE-INTEGRATION.md` and states its requirements before
  its first section, and the README opens with a map of where to start. Moved
  files leave pointers: thirteen published articles link to these paths and
  cannot be edited.

  `tests/test_documentation_is_navigable.py` enforces it, and found two more
  while being written: `GOVERNANCE.md` was unreferenced too, and `ROADMAP.md`
  was in the root with nobody having decided it should be.

## [0.5.0] — 2026-08-17

Two new discovery transports, and fourteen defects found by installing the
project from scratch and using it as a stranger would — on a clean Linux
container, on Windows, and against real hardware that had nothing to do with
home automation. None of them appeared in the backlog. The protocol itself
needed no change on any platform; almost everything corrected here was what
the system said about itself.

### Added

- **SSDP discovery, written from a capture rather than a specification.** A real
  device — a 3D printer on a home network — announced continuously and was
  invisible to the mDNS scan, because it does not use mDNS. Its announcement
  taught two things a reading of the standard would not have.

  **The port is not always 1900.** That printer announces on **2021**. A
  discoverer joining only the standard group would have reported "nothing found"
  about a device shouting every few seconds — the exact false negative the
  searched/skipped reporting exists to prevent, arriving through a different
  door.

  **A vendor-namespaced device type is still a device type.**
  `urn:bambulab-com:device:3dprinter:1` is not a standard URN and it says
  *3dprinter*, which is what a person needs to decide whether to adopt it. The
  vendor namespace is dropped; the vendor's own headers are kept verbatim and
  uninterpreted, because interpreting them is where a product catalogue starts.

  The capture is the test fixture, serial and address redacted. And the same
  announcement showed the limit of all of this: the printer was bound to its
  vendor's cloud, where no local hub can command it. Discovery found it and
  could not have driven it. Finding is not controlling.

- **A discovered device can be kept even when nothing has declared what it
  does.** `/v1/discovery/adopt` required an adapter, written when the only
  discoverer was WiZ and a finding always carried one. Generalising discovery
  exposed the assumption in the worst possible place: the scan would show
  someone their printer and then refuse to let them keep it.

  Such a device is now adopted as **inventory** — known, named, visible in the
  registry, openly unable to act. That is honest only because of work landed
  this week: an adapter-less device is reported as unexecutable at every start,
  and any action on it returns `simulated`. Without those two, adopting an inert
  device would be a trap rather than a step.

  The dashboard shows what the device announced itself as — `3dprinter` tells a
  person what they are looking at, an address does not — and says plainly that
  adding it records it rather than making it actionable. Its empty-scan message
  no longer claims that only WiZ can discover.

- **mDNS/DNS-SD discovery, and a place for discoverers to live.** The scan
  endpoint already argued, in its own docstring, that discovery must not be an
  IP-only idea — and then reached exactly two transports, because the only way
  for a component to be searched was to be an *adapter*. Anything that finds
  without executing had to implement `execute` to be seen, which deformed the
  model to fit the plumbing.

  A hub now registers **transport discoverers** alongside adapters. A discoverer
  only listens and reports; it has a different lifecycle (its library is enough
  — no credentials), a different failure mode (you do not know what you have,
  rather than a device not moving), and a different trust property: enumerating
  someone's network is the first thing an attacker would want.

  `MDNSDiscoverer` covers the class of devices that announce a local API —
  printers, NAS, cameras, Shelly, Tasmota, ESPHome, Matter commissionables — with
  one implementation instead of an adapter per vendor, which is the path the
  project declined when it labelled WiZ and Shelly as reference adapters. The
  service list decides **where to listen**, never what a device can do, and it
  asks the network to enumerate its own types so unknown ones still surface.
  `zeroconf` ships in the core under the rule `pyproject.toml` already states:
  discovery libraries are needed *before* the knowledge that would justify
  installing them.

  **What this deliberately does not do** is turn a discovered service into a
  capability manifest. A `_octoprint._tcp` on the network is not yet a DoSync
  device, because DoSync resolves over declared capabilities and nobody has
  declared any. Who writes that manifest is a separate design question, left
  open.

- **A finding reports what a device announced itself as.** `service_type` and a
  `likely_actionable` ordering hint. An address says where something is; the
  service type says what it claims to be, and it is the part a person can act
  on. Ordering is presentation only — a device outside the hint is still
  reported, just not first — because a scan returning forty unranked entries
  costs the reader more than it saves them.

  Found from the user's chair: preparing a from-scratch install with a real WiFi
  3D printer surfaced that a scan would not see it. The gap was coverage, not
  design.

- **An action that never left the hub says so.** `ActionResult` carries
  `simulated` and `simulated_reason`; `intent_executed` carries
  `actions_simulated`; `direct_action_executed` carries both; and the intent API
  reports them per action and in aggregate.

  The reference deployment ran an SMS notifier whose manifest named no adapter.
  Every `notify` fell back to the simulator, returned `success=True`, and was
  logged at INFO as `Executed:` — for an unknown length of time, on the
  deployment whose drills are this project's evidence. `success` and `simulated`
  answer different questions: `success=False` means something went wrong,
  `simulated=True` means nothing went anywhere. Collapsing them made the Data
  layer mislead by omission, and mislead the AI layer reasoning on top of it —
  an agent told that `notify` succeeded during an emergency concludes the people
  who needed to know were told.

  Three adapters already marked simulation inside `response`. That was the right
  instinct in the wrong place: a caller should not have to know which adapter
  answered to learn whether anything happened.

  `fallback_to_simulated` stays on by default. Simulating was never the problem
  — certification, evaluation corpora and development without hardware all need
  it. Not saying so was.

- **The hub says at boot which devices nothing can act on.** A manifest that
  declares actuators and names no adapter — or names one that is not registered
  — is reported: at registration for new arrivals, and once at startup for the
  whole fleet.

  A device whose manifest names the adapter `"simulated"` is not reported:
  declaring simulation is a legitimate choice — a test device, hardware that has
  not arrived, a certification fixture. The sweep's first hardware run flagged
  one of those alongside a genuinely misconfigured notifier, which is how a
  useful warning becomes noise an operator learns to skip, taking the real
  finding with it. `"none"` is deliberately not treated as such a request: a
  manifest saying "none" is saying it has no adapter, which is the case being
  reported.

  The startup sweep exists because the registration check alone was not enough,
  and hardware validation is what showed it: the reference deployment restarted
  with the check in place and printed nothing, because devices restored from the
  database go straight into the registry and never take the registration path.
  The check covered new arrivals and missed the entire existing fleet — which is
  exactly where a device sits misconfigured for months. The sweep runs after the
  adapters register, since running it earlier would report every device as
  unexecutable.

### Changed

- **The MCP tool descriptions describe the protocol, not one catalogue.** They
  were in Spanish, named a vendor (*"Para luces WiZ soporta…"*) in the contract
  of a generic tool, and documented `all_lights` — a convenience identifier the
  specification does not define — without saying so. An LLM reads those strings
  as the tool's contract. They now state that available actions come from the
  device's own capability manifest, that direct actions are governed under the
  reserved `direct_control` class, and that `all_lights` is client-side fan-out
  rather than a protocol feature.

  `all_lights` also selected on `["light", "wiz"]` — a vendor tag, the
  antipattern TAG-VOCABULARY documents. Now `light` alone; measured on the
  reference deployment, the selection is identical either way.

- **The core and the specification are in English.** 255 lines of Spanish
  remained across 29 files — module headers, docstrings, the MCP tool
  descriptions, user-facing SMS text. An open protocol whose core carries one
  contributor's language cannot be read or implemented by most of the people it
  asks to adopt it. Enforced by a test scoped to `dosync/`, `tools/` and
  `spec/`; `examples/` is deliberately outside it, because a demo narrating one
  deployment in its operator's language is legitimate.

  The first version of that test required three Spanish stopwords on one line
  and let 81 lines through — `Instalación:`, `Características:`,
  `Posición 0-100%` are each a single word, and they are the labels a reader
  sees first. One accented character is now enough, with panel surnames cited in
  decision comments declared as exceptions.

- **Location tags are stated as an open namespace.** The spec listed ten
  locations — `bedroom`, `kitchen`, `garage`, `basement` — in a normative
  document that an industrial or clinical implementer reads, and defined
  `appliance` as a *home* appliance. The code never restricted anything:
  `location_hit` is string equality against `context.location`, which is why the
  clinical and industrial corpora work today with `or-3` and `cell-2`. But the
  document taught that the protocol was a house.

  §5 now says what the mechanism already did: the deployment defines its
  locations, a conforming hub MUST NOT reject one for being absent from any
  list, and the residential names are examples alongside industrial and clinical
  ones. Pinned by a test that resolves an intent against a device tagged
  `death-star` — if an enumeration ever creeps in, it fails.

- **Excluded devices now say what would include them.** A device whose actuators
  fit an intent but whose tags do not is reported as excluded with the tag that
  would change that, plus a new `actuators_fit_resolution` field, instead of
  being silently dropped. Correcting the divergence by simply removing those
  devices would have discarded the one genuinely useful thing the wrong answer
  contained.

  **Consumers of `/v1/intent/explain` should note:** devices that only matched
  on actuator move from `included` to `excluded`. No resolution changes —
  benchmark precision, recall and F1 are unchanged across all four corpora
  (home, industrial, clinical, and the reference deployment snapshot).

- **The universal intent resolution contract is now in the specification.**
  Spec §6.4.1 states the resolution tags and actuators of the five universal
  intents normatively. They previously existed only in
  `_seed_universal_intents()`, so a second implementation written from `spec/`
  alone would resolve `control_access` differently and still pass certification.
  Measured cost of the gap: an industrial door tagged `access` + `security`
  (both standard vocabulary) scores F1 0.00 — roughly a quarter of the
  multi-domain agnosticism gap. The table is pinned to the seed by a test that
  parses it rather than restating it.

### Fixed

- **Three things the dashboard said that were not what the hub did.** All from
  the same from-scratch Windows install, and all of them the interface
  describing the system inaccurately rather than the system misbehaving.

  The header read `disconnected` while devices loaded, scans ran and every call
  returned 200 — the word described the WebSocket, which had no library to speak
  it, and a reader took it to mean the hub was unreachable. A reachable hub
  whose live events are not now says so.

  The token field said `API token…` and nothing else. Help existed behind a `?`
  button, and the project's own author asked where to get a key without finding
  it, which settles how discoverable it was. The field now names where the first
  token appears and points at the button.

  And the scan endpoint has always reported which transports it searched and
  which it skipped — the page discarded both. So a scan that never searched WiZ,
  because pywizlight was missing, told the operator that no device had answered.
  The bulbs were powered on. Nothing answered because nobody asked. The empty
  result now lists what was covered and what was not.

- **The hub served a WebSocket endpoint without a library that speaks it.**
  `uvicorn` without the `standard` extra ships neither `websockets` nor
  `wsproto`, so `/ws` answered 404 on every clean install and the dashboard —
  the first thing the README now tells a new user to open — read `disconnected`
  forever while every other call returned 200. Found on a from-scratch Windows
  install, and it was never a Windows problem: it was every install that did
  not happen to have `websockets` pulled in by something else, which is exactly
  why the reference deployment never showed it.

- **The scan claimed to have searched a transport it had skipped.**
  `discover_wiz` returns an empty list when pywizlight is absent — it logs and
  does not raise — so the scan appended WiZ to `searched` regardless. The same
  Windows install reported *"no devices answered on this network"* about bulbs
  that were powered on and reachable, because the library to reach them was
  missing and nothing said so. Reporting a transport as searched when it was
  skipped is the one failure that whole distinction exists to prevent.

- **A finding from a discovering adapter could not be adopted.** The install
  found a television over Bluetooth, the dashboard offered it, the person named
  it, and adoption answered `422` — because it handled WiZ and adapter-less
  findings and rejected everything else. Doing exactly what the interface asks
  and getting nothing is worse than not being offered the option.

  Such a finding is adopted as inventory now, keeping the adapter that found
  it. The rejection remains for adapters that never discover — MQTT, a
  proprietary bus, a drone that answers no broadcast — because nothing found
  those devices, the request was written by hand, and naming manual
  registration is the honest reply.

- **The Quick Start led with `curl` and mentioned the dashboard much later.** A
  clean install on Windows made the cost obvious: adopting a device needs no
  terminal and no JSON — a 3D printer, a television and a Bluetooth sensor were
  adopted through the dashboard on the reference deployment without a line being
  typed — and the page opened with four API calls, telling anyone who does not
  write code that the project was not for them while a button doing the same job
  sat one section lower. The dashboard comes first now; the API calls are framed
  as what they are, the way to build against DoSync rather than to set it up.

- **Windows was undocumented, and the first command failed there.** Six things a
  clean Windows machine needed that this page did not say: `pipx` is not
  installed with Python on Windows, so the very first command of the Quick Start
  failed before the reader saw anything of the project; `pipx ensurepath`
  requires reopening the terminal; `export` is not a PowerShell command; `curl`
  is an alias for `Invoke-WebRequest`, a different program with a different
  syntax; `setup_pki.sh` is a shell script; and escaping JSON for `curl.exe`
  from PowerShell produces `JSON decode error`, because the escaped quotes are
  passed through literally.

  The hub itself ran on Windows without a change — the protocol was fine and its
  documentation was not.

- **Two cosmetic defects a real scan exposed, and one milestone it reached.**
  The first live scan with all four earlier fixes in place found a 3D printer as
  `3dprinter` at its own address — a device with nothing to do with home
  automation, discovered and correctly identified without an adapter, a vendor
  catalogue, or a line of code written by its operator.

  In the same output: a television's name came back as `75&quot; QLED`, because
  XML escapes its entities and nothing unescaped them — the right bytes and the
  wrong name. And that television appeared twice, because it publishes two UPnP
  devices (a DIAL receiver and an IP control server) with different UUIDs and
  the same hardware behind them. Technically distinct; to the person deciding
  what to adopt, one television reported twice. Findings are now grouped per
  host, keeping the entry that names a device type over one that only says
  `rootdevice`.

- **One device announcing many times was many devices.** SSDP devices announce
  repeatedly — once as `upnp:rootdevice`, once per service, once bare — and each
  announcement carries a different `USN` of the form `uuid:XXX::urn:YYY`. Keyed
  on the whole USN, a network with two devices reported twelve findings, and the
  dashboard asked about every one of them in its own dialog. Identity is the
  uuid before `::`, and the announcement that names a device type wins over the
  one that only repeats the uuid.

- **The hub discovered its own search.** Multicast returns to the sender, so
  every scan received the hub's own M-SEARCH, parsed it as an announcement, and
  reported the hub as a device offering `ssdp:all` — once per port.

- **A device is named by its description document when it serves one.** SSDP
  headers give a type; the document at `Location` gives `friendlyName`,
  `manufacturer` and `modelName`. A television announced itself as
  `IPControlServer` in its headers and as a `75" QLED` by Samsung in its
  document, and only one of those is worth showing someone. Best-effort: a
  device that does not serve the document is still a finding, because discovery
  must not depend on a second request succeeding.

- **SSDP `Location` comes in two shapes, and the parser knew one.** A 3D printer
  sent a bare address (`Location: 192.0.2.91`); a TV on the same network sent a
  full URL (`Location: http://192.0.2.105:9110/ip_control`). Written against the
  printer, the parser split on `/` and reported every device of the second kind
  at the address `http:` — which showed up in the dashboard offering to adopt
  something "@ http:".

  Written from one capture, broken by the next capture on the same network. Both
  shapes are now fixtures. A device is also named by what it called itself
  rather than by its Location URL: vendors publish a name under their own header
  (`DevName.bambu.com`), and the first attempt to read those tested the whole
  key for a `name` suffix, which matches nothing because the key ends in the
  vendor's domain.

- **The mDNS meta-query was asked and never used.** `_services._dns-sd._udp`
  asks a network to name every service type it offers, and its answers are
  *types*, not devices — so a scan has to open a browser for each one. Nothing
  did. The first real run returned only the types hard-coded in the list, while
  the docstring promised that unknown ones would still surface and a test
  asserted the query was present. The query was present and inert.

  Two smaller things the same run showed: one host announcing on loopback, the
  LAN and a docker bridge came back as three findings instead of one, and the
  hub reported finding itself.

- **The discoverer registry was consulted and never filled.** The scan loop
  shipped; the registration did not. A `str.replace` whose anchor did not match
  left the file untouched and reported nothing — `replace` returns the original
  string rather than failing — so the endpoint asked a registry no code ever
  built.

  On the reference deployment the scan returned 200 with mDNS in neither
  `searched` nor `not_searchable`: absent entirely, which is the one outcome the
  searched/skipped reporting exists to make impossible. Every unit test passed
  throughout, because they exercised the pieces and none asserted the pieces
  were connected. There are now tests for the wiring itself.

- **A reference adapter no longer presumes the operator's hardware.** The WiZ
  adapter logged a WARNING at import time on every hub — *"pywizlight not
  installed. Install with: pip install pywizlight"* — including on hubs whose
  operator owns nothing from that vendor and never will. It was also the only
  adapter registered unconditionally: BLE checks whether its library imports,
  MAVLink is opt-in, the Home Assistant bridge needs a token.

  That contradicted the project's own adapter taxonomy, which calls WiZ and
  Shelly *reference* adapters — worked examples of how an adapter is written,
  not endorsement. A worked example does not get to tell a stranger what to
  install.

  It now registers only when its library is present and says nothing when it is
  not. An operator who has registered a WiZ device is told where it matters
  instead: the startup sweep names their device and says its actions will be
  simulated.

- **The Quick Start did not run as written.** A clean-room install — `pipx
  install dosync` on a machine with nothing on it — worked: the package
  installed, the hub started, printed its key, and the protocol did everything
  it claims. Then all four documented `curl` commands returned `401 Missing
  Authorization header`, because none of them carried the token the hub had just
  printed, and nothing told the reader to keep it.

  Nothing was broken. The first minute of a stranger's experience simply looked
  like it was, immediately after the page said "that is a working hub" — which
  is the worst shape a defect can take for a project with no users yet.

  `tests/test_quickstart_is_runnable.py` now checks that every documented
  request to an authenticated endpoint carries a token, and that the reader is
  told where that token comes from. Its own first version was vacuous: it listed
  `"/"` among the public paths and matched with `startswith`, so every path
  counted as public and the check passed while the header was missing — the same
  false positive as a grep for "FOUND" matching "NOT FOUND".

- **The README carried the access section twice.** Two versions of "how to set
  or disable the API token" sat one after the other, saying nearly the same
  thing in different words — a rewrite that never deleted the original. The
  second is the better one (it notes that `DOSYNC_AUTH` in the environment wins
  over the dashboard, and that changing access is recorded in the audit chain),
  so the first was removed.

- **The README understated its own API by more than three times**, listing "12+
  endpoints" against 44. Of all the numbers a project can get wrong, this is the
  one that costs it something.

- **The public site advertised four things that were no longer true.** Its
  roadmap still read *"IEEE WF-IoT 2026 — submitted, decision pending"* a month
  after the decision arrived; it offered `pip install dosync` at 0.4.2 with
  0.4.3 on PyPI; it claimed 894 automated tests against 930; and it listed the
  Node.js implementation as Done, which the README had requalified the day
  before.

  The first one is the one that matters, and not because of the paper. The page
  carries a section titled *"We audited the five properties we advertise. Two of
  them were false."* A line announcing a pending decision that resolved a month
  earlier is exactly what that section promises does not happen here.

  The test count had been corrected twenty-four hours earlier — 866 to 894 — and
  was stale again by morning. An exact number in a static page is a promise to
  update it every week and nobody keeps it, so the site now states a floor that
  writing more tests cannot falsify, and `tests/test_public_claims.py` checks
  the floor, the version, the conformance figure, that no decision is described
  as pending, and that the README and the site describe dosync-node the same way.

- **The Concepts series taught the tag antipattern.** Part 5 presents a
  Capability Manifest as the worked example of how to declare a device, and the
  example carried `["light", "climate", "smart-plug", "emergency", "wiz"]` —
  three tags the project's own vocabulary lists as deprecated: a vendor name, a
  role the device does not have, and a capability a bulb does not have. The
  material teaching people to tag devices was teaching them to tag devices
  wrong.

  Corrected, and the original kept as the lesson: those three are the three
  mistakes everyone makes, and the deployment that wrote this protocol had all
  of them for two months.

- **A working notification template no longer breaks the notification.** The
  first implementation passed the protocol's own fields as keywords alongside
  `**context`, so a template using `{location}` with a context that carried one
  — most emergencies — raised `TypeError`, and the exception escaped
  `_build_message` and took the whole notification with it.

  The fallback for *broken* templates had been written and tested; the case
  where a template *works* had not, and it was the reference deployment that
  would have found out, during an emergency. Context now provides the base
  fields and the protocol's override them, `TypeError` and `ValueError` join
  the caught set — a template must never be able to silence an alert — and
  `tests/test_notification_templates.py` covers the rendering paths that were
  missing.

- **The repository no longer carries one deployment's configuration.** An audit
  found the reference deployment across the tree: its LAN address in the
  certification CLI's own `--help`, in `setup_pki.sh`, in the benchmark docs and
  in the public site; `/home/<user>/...` hard-coded in a sensitivity tool that
  therefore ran on exactly one machine; the operator's device inventory inside
  the **normative tag vocabulary**; and room names — one of them a child's
  bedroom — in evaluation fixtures, demos, the GPIO adapter and `index.html`.

  A protocol that calls itself domain-agnostic cannot ship one household as its
  worked example. Identifiers are now role-based and domain-neutral
  (`light-zone1-01`, not `wiz-cocina-01`), addresses are placeholders or
  documentation ranges, and the paper and docs were renamed in step so the
  published tables still resolve against the published fixtures. Benchmark
  metrics are unchanged, which is how the rename was verified.

  Also translated the remaining Spanish docstrings and comments in the core and
  the adapters: the project requires English, and one contributor's language in
  a product surface is the same defect in a different form.

  The rule is now written in CONTRIBUTING.md and enforced by
  `tests/test_no_operator_data.py`, with an allow-list that must carry a reason.
  Two prior design panels had already decided this and the repository drifted
  anyway — a rule without a test is an intention.

- **The explanation and the decision now evaluate the same devices.** `explain()`
  reported devices as *included* that `resolve()` structurally could not act on:
  the two disagreed on who the candidates were. `resolve()` selected through the
  tag index, `explain()` iterated every active device, so a device matching only
  on **actuator** scored 12 in the explanation and was never a candidate in the
  decision.

  Measured across three registries: 2 in the reference deployment
  (`ensure_safety`), 2 industrial, 5 clinical — including an operating-room
  ventilation unit and a patient-facing display, both listed as participating in
  an emergency that never touches them. An operator auditing *"what does my
  system do in an emergency?"* planned around devices that would not move.

  This contradicted the project's first advertised property: the score reported
  is the score decided with. v9 (0.4.0) unified the scoring **formula** and left
  the candidate **set** split. Both callers now share `_candidates()`, which also
  owns the emergency force-inclusion that previously lived inside `resolve()`
  alone — sharing the set without carrying that rule would have fixed one
  divergence by creating another, in emergencies.

  Found by measuring, not by reading: it surfaced while evaluating a proposal to
  select devices by declared actuator, which measured zero change because the
  hard filter was never the gate — the candidate index was.

- **A withdrawn device is no longer planned into an emergency.** `active()`
  filters quarantined devices and its docstring states why — "it must not be
  planned into an emergency, because the operator already believes it is gone".
  `find_by_tags()` and `find_emergency_capable()` are raw indexes and filtered
  nothing, so `resolve()` planned them regardless: the contract was documented
  in one method and broken in two.

  Found on the reference deployment by counting, once explain and resolve shared
  a candidate set: 21 devices reported for `ensure_safety`, 20 for every other
  intent. The extra one was `luz-declarativa`, quarantined after its declarative
  file was removed and entering every emergency since — through the emergency
  force-inclusion, carrying no emergency tag, so no tag audit would have shown
  it. Force-inclusion exists to beat the tag filter, not the operator.

- **Importing a module no longer mutates the environment.** The notifications
  adapter read a `.env` at import time and applied it with
  `os.environ.setdefault`, silently, inside a bare `except Exception: pass`.
  Two tests failed on the reference deployment and passed everywhere else: they
  deleted `DOSYNC_POLICIES` with monkeypatch, an import ran, and `setdefault`
  put it straight back — a test cannot isolate an environment that an import
  un-isolates. Loading is now an explicit `load_env_file()` call the hub makes
  once at startup, reporting how many settings it applied, and Twilio settings
  are read when used rather than frozen at first import.

- **The operator-data check no longer reports clean while missing things.** Its
  first published version scanned seven file extensions and four kinds of hit,
  and an independent audit of the same commit found four categories it had
  waved through: systemd units carrying `/home/<user>` and the deployment
  address (`.service` was not scanned), a SQL export with room names (`.sql`
  was not scanned), the reference deployment's device identifiers in the spec's
  JSON schemas, `concepts.html` and an example policy file (nothing looked for
  identifiers at all), and vendor brands in a benchmark `.py` (that check only
  read `.json`).

  A test that reports clean while missing four categories is worse than no test,
  because it converts an unexamined repository into an examined one. It now
  scans every tracked text file and looks for identifiers too, and the systemd
  units ship as templates against `/opt/dosync` rather than one person's home
  directory.

### Removed

- **A country's emergency number is no longer inside the protocol.** The SMS
  body for `ensure_safety` ended with `Llamar al 107 (SAME)` — one country's
  medical emergency service, hard-coded in the notifications adapter. An
  operator anywhere else received, during a real emergency, a number that does
  not answer. It was the only finding of its audit with a physical consequence.

  It was **not** made configurable. An option for "who to call" still assumes
  there is someone to call: an industrial deployment stops a line, an aerial one
  notifies a ground station. The five hand-written message templates went with
  it. What remains is what the hub can state truthfully in any domain — which
  intent fired, at what urgency, where, and any message the caller passed — and
  a deployment that wants its own wording supplies
  `DOSYNC_NOTIFICATION_TEMPLATES`. A broken template logs and falls back rather
  than silencing an emergency notification.

## [0.4.3] — 2026-08-08

### Changed
- **A deployment now has one place to live.** Configuration resolves
  `~/.config/dosync/` → `/etc/dosync/`; state (audit chain, PKI, checkpoints,
  archived segments) goes to `~/.local/state/dosync/` or `/var/lib/dosync/`.
  Paths cascade because the tension is real: `pipx` installs as a user who
  cannot write to `/etc`, a systemd unit runs as root and should.

  Found preparing to reflash the reference deployment, whose configuration lived
  in nine places — four of which its own author had forgotten, and three of
  which sat inside a git clone where `git clean -fdx` would have destroyed a
  42,000-entry audit chain and the CA's private key. This protocol argues its
  evidence survives root access; it did not survive tidying a repository.

  **Nothing breaks.** An explicit `DOSYNC_*` variable always wins, an existing
  database in the working directory keeps being used with a warning saying where
  it belongs, and finding data in two places raises rather than choosing —
  choosing wrong means writing to one chain while auditing another.

  The PKI directory is created 0700; it previously inherited whatever it got.

- **The hub says when it is only reachable locally.** Binding to loopback stays
  the default, but a headless Raspberry Pi whose operator is on SSH now gets
  told how to reach the dashboard from another machine, instead of a browser
  that will not connect and no explanation. Found by installing from PyPI on a
  clean machine and trying.

### Documentation
- `docs/DEPLOYMENT-LAYOUT.md` — where a deployment lives, how to migrate an
  existing one, and backup as two directories instead of nine locations.
  Deliberately not in the protocol spec: mandating Linux paths would tie an
  implementation in Rust on FreeBSD to conventions it does not share.

## [0.4.2] — 2026-08-01

A large release. Two of the five properties this project advertises were audited
against the code and found to be **false as stated**; both are now true and
tested. Alongside that, the work needed to make DoSync usable by someone who is
not a developer.

### Security

- **`POST /v1/device/action` bypassed the policy engine and the audit chain.**
  A device could be actuated with no chain entry, and a deployment policy
  forbidding it could be sidestepped by calling here instead of firing an intent.
  The MCP device-control tool used this path, so the bypass belonged to the AI
  rather than to an operator. Direct actions are now evaluated under the reserved
  `direct_control` intent class and always audited.
- **The audit chain did not detect truncation or wholesale rewriting.** Entries
  now carry a monotonic `seq`; a head high-water mark is kept in a separate
  table; and `db audit-checkpoint` emits an Ed25519-signed statement of the chain
  head to be stored off the hub — the only layer that detects a history rewritten
  by someone with full database access. `docs/AUDIT-THREAT-MODEL.md` states what
  each layer does and does not catch, including the rows that read "not
  detected".
- **`POST /v1/heartbeat/signed`** — liveness for hardware that cannot do TLS,
  authenticated by HMAC over the device's provisioning token. **Disabled by
  default.** Provides message authenticity and replay resistance; provides NO
  confidentiality — `device_id`, timestamp and report travel readable. Devices
  using it are marked `report_channel: signed_plaintext`. See spec §7.10 and the
  threat model before enabling it.
- **Third-party adapters via entry points** (`dosync.adapters`). Such an adapter
  runs inside the hub with the hub's permissions: loading one is logged at
  WARNING, recorded in the audit chain, and reported as `kind: third_party`
  regardless of what the plugin claims about itself. DoSync does not and will not
  download adapter code from a remote source (DESIGN-PRINCIPLES).
- Access is manageable without a shell: `GET/POST /v1/auth/mode` and
  `POST /v1/auth/token`, plus controls in the dashboard. Choose a password, or
  turn authentication off. `DOSYNC_AUTH` in the environment still wins, and the
  hub says so rather than silently ignoring the request. Every change is audited.

### Devices

- **Scan and adopt.** `GET /v1/discovery/scan` lists candidates on every
  searchable transport and registers nothing; `POST /v1/discovery/adopt`
  registers one under a name the operator chose. Scanning searches WiFi and
  Bluetooth out of the box.
- **Declarative adapters** — describe a device in YAML or JSON instead of writing
  code. HTTP and MQTT. Six worked examples ship in `examples/declarative/`,
  including a 3D printer and an industrial conveyor. A file that disappears
  QUARANTINES its device rather than deleting it: it leaves intent resolution,
  stays in the inventory, and removal remains an operator's act.
- `PATCH /v1/devices/{id}` renames a device without re-registering its manifest.
- `GET /v1/adapters` reports which technologies a hub speaks and on what basis
  each ships — `ecosystem` (an open standard), `reference` (one vendor's product,
  a worked example and not an endorsement), `infrastructure`, or `third_party`.

### Correctness

- **Two same-rank emergencies on one device are no longer silent.** Both execute
  and the later determines the final state, which is a fact about the deployment;
  it is now recorded as `concurrent_same_rank_claims` instead of being invisible.
- **Verification can accept a pushed reading** (`accept_cached_within_s`), so
  push-only sensors can verify at all. The window is measured against the
  ACTION, not the clock — a reading that predates dispatch confirms nothing.
  `VerificationResult.evidence` distinguishes `polled` from `pushed`, because
  `verified` must not mean two different things. New status
  `no_change_reported`: a change-reporting sensor that stayed silent is healthy,
  not absent.
- The hub archives its own audit chain while running (`DOSYNC_AUDIT_MAX_LIVE`),
  and emits checkpoints on a schedule (`DOSYNC_CHECKPOINT_INTERVAL`, daily).

### Interface

- The dashboard **ships with the package**. It never had: it sat at the
  repository root, so no install carried it, and the packaging move broke its
  path in clones too.
- It follows the scheme it was loaded over — it hardcoded `http://`, so on any
  TLS deployment the browser blocked it silently.
- The intent launcher renders the deployment's own intent classes instead of
  eight hardcoded home scenarios, and the version comes from the API instead of
  reading `v0.1` for three releases.
- Devices can be scanned, renamed and removed from the browser; an empty hub says
  what to do next; the certificate warning a self-signed hub produces is
  explained per platform.

### Packaging

- `bleak`, `pyyaml`, `aiohttp` and `paho-mqtt` are core dependencies. Discovery
  and declarative adapters are advertised capabilities, and a dependency needed
  to use one cannot be optional (DESIGN-PRINCIPLES).
- `pipx install dosync` is the documented path: plain `pip install` fails on
  Raspberry Pi OS, Debian 12+ and Ubuntu 23.04+ (PEP 668).

### Audit tooling — behaviour change

- **`db audit-verify` performs additional checks and can fail where it
  previously passed.** Besides the hash links it compares the chain against a
  head mark recorded separately, and against a signed checkpoint when
  `--checkpoint` is given. Anyone running this in cron or CI should expect a
  non-zero exit on a chain whose tail was removed — which is the point, but it
  is new behaviour on an existing command. A legitimate `audit-archive` does NOT
  trip it.
- `db audit-checkpoint` emits the signed head statement described above.
- `DOSYNC_AUDIT_HEAD_EVERY` (default 25) controls how often the head mark is
  persisted.

### Documentation

- `docs/CONFIGURATION.md` — all 49 settings, **generated from the source**, with
  a test that fails when it drifts.
- Spec §7.8 lists all 32 audit event types, §7.9 the complete endpoint surface,
  §7.10 signed heartbeats. `python3 -m dosync.spec_coverage --check` fails when
  the implementation grows past the specification.
- README leads with governance and accountability rather than "semantic layer",
  and answers how DoSync differs from W3C Web of Things and MCP.

## [0.4.1] — 2026-07-22

First published release. `pip install dosync`.

### Fixed
- **The container lost its database on every restart.** `Dockerfile` and
  `docker-compose.yml` set `DOSYNC_DB_PATH`; the hub reads `DOSYNC_DB`. Nothing
  failed and nothing warned — the database was simply written inside the image
  instead of the mounted volume, so `docker compose down` destroyed the audit
  chain each time. The compose files now use the correct name, the hub accepts
  the old one as a deprecated alias (with a warning) so existing deployments
  keep their data, and a structural test now fails if any deployment file sets a
  `DOSYNC_*` variable no code reads.
- **The version was declared in three places that disagreed.**
  `dosync/__init__.py` said `0.1.0`, `server.py` hardcoded `0.4.0` four times,
  and `pyproject.toml` carried its own copy — so `import dosync;
  dosync.__version__` reported a number three releases stale. `__init__.py` is
  now the single source; pyproject reads it and the server imports it.
- License metadata moved to an SPDX expression (`license = "Apache-2.0"` plus
  `license-files`), removing three setuptools deprecation warnings whose builds
  stop being supported in February 2027.
- The startup log announced port 47200 no matter where the hub was listening.
  It now reports the real port and the database path — an installed
  `dosync-hub` writes to the current directory by default, which surprises
  people who run it from different places.

### Also in 0.4.1

*These entries spent nine days under `[Unreleased]` after their contents had
shipped, so a reader saw published functionality marked as not released.
Closing a version means moving the heading, and it was missed at the time.*

### Added
- **The project is installable.** `pip install dosync` now provides the library
  and three console scripts — `dosync-hub`, `dosync-manage`, `dosync-certify`.
  Until now DoSync could only be run from a clone, which put the largest
  friction at the very first step: evaluating it required cloning a repository,
  resolving dependencies by hand and setting `PYTHONPATH`. Optional extras
  (`dosync[wiz]`, `[ha]`, `[mqtt]`, `[ble]`, `[sms]`, `[mavlink]`, `[mcp]`,
  `[all]`) keep the core install free of libraries for hardware you do not own.
- `verify_with` bindings and independent-observation verification (spec §7.5):
  an action can declare which sensor confirms its effect, producing a
  `verification` result separate from `success` — `verified`, `contradicted`,
  `unverifiable` or `unverified`.
- Device-initiated heartbeat, `POST /v1/heartbeat` (spec §7.4), for devices the
  hub cannot poll, plus cause attribution for unreachable devices.
- Conformance certification tier (52 checks) covering the 0.4 protocol features.
- Anchored audit-chain archiving: `dosync-manage db audit-archive` segments the
  chain while keeping it verifiable end to end.
- Formal claim state machine for concurrent intents (spec §3.1) with invariants
  bound to the tests that would catch their violation.

### Changed
- The hub application, operator CLI and certification suite moved into the
  package (`dosync/server.py`, `dosync/manage.py`, `dosync/certify.py`) so they
  ship with an install. The repository-root `server.py`, `manage.py` and
  `certify.py` remain as aliases, so `uvicorn server:app`, existing systemd
  units, and `python3 manage.py ...` keep working unchanged.
- The container image now installs the built wheel instead of copying loose
  scripts: the image runs exactly what a user's `pip install` produces.
- Retired every deprecated `asyncio.get_event_loop()` call.

### Fixed
- **The connection indicator flickered between "live" and "live events
  unavailable" on a hub that was never actually disconnecting.** The dashboard
  auto-connects on page load using a saved token; pressing Connect by hand
  while that was in flight created a second WebSocket. Each socket's `onclose`
  scheduled its own reconnect independently, so an old socket closing after a
  newer one had already reported "live" flipped the status back down and
  queued a redundant retry — not a real drop, two generations of `connect()`
  briefly disagreeing about which was current. Found reinstalling on Windows
  from scratch, the fourth thing that install turned up. A generation counter
  now guards every socket callback: once superseded, a stale socket's events
  are inert.
- **A security alert that had never fired.** `register_device` raises an
  `alert_anomaly` intent when a device's capabilities change without a firmware
  version bump ("may indicate compromise"). It called `execute_intent` without
  its required `executor` argument, so every invocation raised `TypeError` —
  swallowed whole by a bare `except Exception: pass`. The anomaly was always
  written to the audit chain, so the evidence existed; the alert itself was dead
  for as long as the code had existed. Hub-initiated intents now run through the
  same executor, arbitration and auditing as any other.
- A stray `@dataclass` on the `VerificationStatus` enum made every verification
  status compare equal to every other (`contradicted == verified` was `True`)
  and left the type unhashable.
- `pytest.ini` had no `asyncio_mode`, so coroutine tests were reported as passed
  without being executed.
