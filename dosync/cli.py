"""Console entry points for an installed DoSync.

`pip install dosync` should give you a hub you can actually run — not a library
you still have to wire up. This module is the thin layer that makes that true.
"""
import argparse
import os
import sys


def hub(argv=None) -> None:
    """Run the DoSync hub (console script: `dosync-hub`).

    Deliberately thin: every real setting is already an environment variable
    read by the application itself, because a deployment configures a hub
    through its environment (systemd, Docker, compose), not through flags that
    would then exist in two places and disagree. The flags below are only the
    ones you need before the application starts — where to listen.
    """
    from dosync._console import utf8_stdio
    utf8_stdio()
    parser = argparse.ArgumentParser(
        prog="dosync-hub",
        description="Run the DoSync hub.",
        epilog=(
            "Configuration is by environment variable, e.g.:\n"
            "  DOSYNC_DB=/var/lib/dosync/dosync.db   database path\n"
            "  DOSYNC_AUTH=true                      require bearer auth\n"
            "  DOSYNC_TOKEN=<token>                  the bearer token\n"
            "  DOSYNC_POLICIES=/etc/dosync/policies.json   deployment policies\n"
            "  DOSYNC_CERTIFY=true                   certification mode (in-memory DB)\n"
            "\nSee the deployment guide for the full list."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--host", default=os.environ.get("DOSYNC_HOST", "127.0.0.1"),
                        help="interface to bind (default: 127.0.0.1 — loopback. "
                             "Use 0.0.0.0 to accept connections from the network)")
    parser.add_argument("--port", type=int, default=int(os.environ.get("DOSYNC_PORT", "47200")),
                        help="port to listen on (default: 47200)")
    parser.add_argument("--reload", action="store_true",
                        help="auto-reload on code changes (development only)")
    parser.add_argument("--log-level", default="info",
                        choices=["critical", "error", "warning", "info", "debug", "trace"])
    args = parser.parse_args(argv)

    try:
        import uvicorn
    except ImportError:  # pragma: no cover - install-time problem, not runtime
        sys.exit("uvicorn is required to run the hub: pip install 'dosync'")

    # Publish the real values so the application can report them accurately: the
    # startup log used to announce a hardcoded 47200 no matter where the hub was
    # actually listening.
    os.environ["DOSYNC_PORT"] = str(args.port)
    os.environ["DOSYNC_HOST"] = args.host

    # Binding to loopback is the right default — a hub reachable from the whole
    # network because nobody chose that is worse than one that needs a flag. But
    # the commonest deployment is a headless Raspberry Pi whose operator is on
    # SSH and wants the dashboard from their laptop, and "Uvicorn running on
    # http://127.0.0.1" does not tell them why their browser cannot connect.
    #
    # Found by installing from PyPI on a clean machine and trying to open the
    # dashboard from another one. The default does not change; the silence does.
    if args.host in ("127.0.0.1", "localhost", "::1"):
        print()
        print("  Listening on loopback only — reachable from this machine at")
        print(f"      http://localhost:{args.port}")
        print("  To reach it from another machine on your network:")
        print(f"      dosync-hub --host 0.0.0.0 --port {args.port}")
        print("  (that exposes the hub to your local network; it keeps requiring")
        print("   a token, and TLS is a separate step — see setup_pki.sh)")
        print()

    uvicorn.run("dosync.server:app", host=args.host, port=args.port,
                reload=args.reload, log_level=args.log_level)


# `dosync <command>`: one name in front of the commands this package installs.
# The MCP Registry starts a server published on PyPI as `uvx <package> <args>`,
# and uvx runs the executable named like the package. Until 0.10.0 there was no
# `dosync` executable (only dosync-hub, dosync-mcp, ...), so an agent that found
# DoSync in the registry had nothing to start. It starts `dosync mcp`.
COMMANDS = {
    "hub": ("dosync.cli", "hub", "run the hub (same as dosync-hub)"),
    "mcp": ("dosync.mcp_cli", "main", "run the MCP server your agent starts (same as dosync-mcp)"),
    "manage": ("dosync.manage", "main", "manage a hub: devices, keys, policies (same as dosync-manage)"),
    "certify": ("dosync.certify", "main", "run the conformance suite against a hub (same as dosync-certify)"),
}


def _usage() -> str:
    from dosync import __version__
    lines = [f"DoSync {__version__}", "", "usage: dosync <command> [options]", "", "commands:"]
    lines += [f"  {name:<9}{text}" for name, (_, _, text) in COMMANDS.items()]
    lines += ["", "`dosync <command> --help` shows that command's options."]
    return "\n".join(lines)


def main(argv=None) -> None:
    """Console script `dosync`: dispatch to the command named first."""
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(_usage())
        return
    if argv[0] in ("-V", "--version"):
        from dosync import __version__
        print(__version__)
        return
    name, rest = argv[0], argv[1:]
    if name not in COMMANDS:
        sys.exit(f"dosync: unknown command {name!r}\n\n{_usage()}")
    import importlib
    module, func, _ = COMMANDS[name]
    # Each command parses sys.argv itself; give it its own, named as typed.
    sys.argv = [f"dosync {name}", *rest]
    getattr(importlib.import_module(module), func)()


if __name__ == "__main__":  # pragma: no cover
    hub()
