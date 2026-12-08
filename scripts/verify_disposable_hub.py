#!/usr/bin/env python3
"""CI-only registration check. Run inside a fresh, network-isolated test Hub."""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.catalog import CatalogError, NoRedirect, load, register

ORIGIN = "http://127.0.0.1:3000"
NAME = "community-smoke-github"


def request(method, path, body=None, token=None):
    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    if token:
        headers["x-auth-token"] = token
    req = urllib.request.Request(
        ORIGIN + path, method=method, headers=headers,
        data=None if body is None else json.dumps(body).encode(),
    )
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    try:
        with opener.open(req, timeout=15) as result:
            return result.status, json.loads(result.read(1048576))
    except urllib.error.HTTPError as error:
        # The native importer returns structured duplicate details with HTTP 400.
        try:
            body = json.loads(error.read(1048576))
        except (ValueError, OSError):
            body = {}
        return error.code, body


def main():
    if os.environ.get("CATALOG_DISPOSABLE_SMOKE") != "1":
        raise RuntimeError("Run only in the isolated CI container")
    password = os.environ["ADMIN_PASSWORD"]
    status, data = request("POST", "/api/auth/login", {"username": "admin", "password": password})
    if status != 200 or data.get("success") is not True or not data.get("token"):
        raise RuntimeError("Synthetic admin login failed")
    token = data["token"]
    status, _ = request("GET", "/api/servers")
    if status not in (401, 403):
        raise RuntimeError("Anonymous dashboard request was not denied")
    manifest = load()["github"]
    if "--verify-only" not in sys.argv:
        status, _ = request("GET", "/api/servers/" + NAME, token=token)
        if status != 404:
            raise RuntimeError("Disposable test server unexpectedly exists")
        register(manifest, ORIGIN, NAME, True,
                 prompt=lambda _: token, confirm=lambda _: "CREATE " + NAME)
        try:
            register(manifest, ORIGIN, NAME, True,
                     prompt=lambda _: token, confirm=lambda _: "CREATE " + NAME)
        except CatalogError as error:
            if "already exists" not in str(error):
                raise
        else:
            raise RuntimeError("Duplicate registration was not rejected")
    status, data = request("GET", "/api/servers/" + NAME, token=token)
    if status != 200 or data.get("success") is not True:
        raise RuntimeError("Could not retrieve created server")
    config = data["data"]["config"]
    if config.get("enabled") is not False or config.get("visibility") != "private":
        raise RuntimeError("Registration is not disabled/private")
    if config.get("oauth", {}).get("identityMode") != "personal":
        raise RuntimeError("Personal OAuth configuration was not retained")
    if config.get("url") != "https://api.githubcopilot.com/mcp/x/all":
        raise RuntimeError("Unexpected upstream URL")
    template = json.loads((Path(__file__).resolve().parents[1] / "templates" / "github-personal.json").read_text())
    template_name = next(iter(template["servers"]))
    if "--verify-only" not in sys.argv:
        status, result = request("POST", "/api/templates/import", template, token)
        if status != 200 or result.get("data", {}).get("serversCreated") != 1:
            raise RuntimeError("Native template import failed")
        status, result = request("POST", "/api/templates/import", template, token)
        if status not in (200, 400) or result.get("data", {}).get("serversCreated") != 0 or result.get("data", {}).get("serversSkipped") != 1:
            raise RuntimeError("Native template duplicate was not skipped")
    status, result = request("GET", "/api/servers/" + template_name, token=token)
    cfg = result.get("data", {}).get("config", {})
    if status != 200 or cfg.get("enabled") is not False or cfg.get("visibility") != "private":
        raise RuntimeError("Native template did not retain disabled/private state")
    if cfg.get("oauth", {}).get("identityMode") != "personal" or cfg.get("url") != config.get("url"):
        raise RuntimeError("Native template authentication or URL changed")
    print("Disposable API registration and native template import verified; no provider credentials or real accounts used.")


if __name__ == "__main__":
    main()
