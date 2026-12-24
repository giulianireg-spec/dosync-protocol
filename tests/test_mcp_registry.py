"""The MCP Registry entry (`server.json`) agrees with the package it points at.

The registry starts a server published on PyPI as `uvx <identifier> <args>` and
accepts it only if the README PyPI shows carries `mcp-name: <name>`. Each of
these checks is a way the entry could be published and still not start: a
version PyPI does not have, a name the README does not claim, an executable
uvx cannot find, an MCP library the core install does not bring.
"""
import json
import re
from pathlib import Path

import pytest

import dosync
from dosync import cli

REPO = Path(__file__).resolve().parent.parent
SERVER = json.loads((REPO / "server.json").read_text())
PACKAGE = next(p for p in SERVER["packages"] if p["registryType"] == "pypi")
# Read with re: CI also runs Python 3.10, which has no TOML parser.
PYPROJECT = (REPO / "pyproject.toml").read_text()


def _setting(key: str) -> str:
    return re.search(rf'^{re.escape(key)}\s*=\s*"([^"]+)"', PYPROJECT, re.M).group(1)


def test_the_entry_names_the_version_being_released():
    assert SERVER["version"] == dosync.__version__
    assert PACKAGE["version"] == dosync.__version__, "the registry refuses a version PyPI does not have"


def test_the_readme_claims_the_name():
    # PyPI shows the README as the description; the registry looks for this there.
    assert _setting("readme") == "README.md"
    readme = (REPO / "README.md").read_text()
    found = re.findall(r"mcp-name:\s*(\S+?)\s*(?:-->|$)", readme, re.M)
    assert found == [SERVER["name"]]
    assert SERVER["name"].startswith("io.github.giulianireg-spec/"), \
        "the release publishes with this repository's GitHub identity"


def test_the_entry_points_at_this_package():
    assert PACKAGE["identifier"] == _setting("name")
    assert PACKAGE["registryBaseUrl"] == "https://pypi.org"
    assert PACKAGE["transport"] == {"type": "stdio"}
    assert len(SERVER["description"]) <= 100, "the registry's limit"
    assert SERVER["repository"]["url"] == _setting("Repository")


def test_uvx_finds_an_executable_named_like_the_package():
    scripts = PYPROJECT.split("[project.scripts]", 1)[1].split("\n[", 1)[0]
    assert re.search(rf'^{PACKAGE["identifier"]}\s*=\s*"dosync.cli:main"', scripts, re.M)
    assert [a["value"] for a in PACKAGE["packageArguments"]] == ["mcp"]
    assert "mcp" in cli.COMMANDS


def test_the_mcp_library_comes_with_it():
    # It is an optional extra; without it `dosync mcp` can only say so.
    extra = re.findall(r'"([^"]+)"', re.search(r"^mcp\s*=\s*\[(.*?)\]", PYPROJECT, re.M).group(1))
    with_ = [a["value"] for a in PACKAGE["runtimeArguments"] if a["name"] == "--with"]
    assert with_ == extra


def test_the_environment_it_declares_is_what_the_server_reads():
    src = (REPO / "dosync" / "mcp_server.py").read_text()
    for var in PACKAGE["environmentVariables"]:
        assert f'"{var["name"]}"' in src, var["name"]
    token = next(v for v in PACKAGE["environmentVariables"] if v["name"] == "DOSYNC_TOKEN")
    assert token["isSecret"] is True


def test_dosync_alone_lists_the_commands(capsys):
    cli.main([])
    out = capsys.readouterr().out
    assert dosync.__version__ in out
    for name in cli.COMMANDS:
        assert f"  {name}" in out


def test_an_unknown_command_says_so():
    with pytest.raises(SystemExit) as e:
        cli.main(["frobnicate"])
    assert "unknown command 'frobnicate'" in str(e.value)


def test_dosync_mcp_is_dosync_mcp(monkeypatch, capsys):
    from dosync import mcp_cli
    seen = {}
    monkeypatch.setattr(mcp_cli, "main", lambda: seen.setdefault("argv", list(__import__("sys").argv)))
    cli.main(["mcp", "--check"])
    assert seen["argv"] == ["dosync mcp", "--check"]
