#!/usr/bin/env python3
"""Offline integration catalogue; explicit create-only dashboard registration."""
import argparse
import getpass
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"[a-z][a-z0-9-]{0,62}\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
EXPECTED = {
    "type": "streamable-http", "url": "https://api.githubcopilot.com/mcp/x/all",
    "enabled": False, "visibility": "private", "oauth": {"identityMode": "personal"},
    "tags": ["github", "optional"],
    "repositoryUrl": "https://github.com/github/github-mcp-server",
    "documentationUrl": "https://github.com/github/github-mcp-server",
}
REQUIRED = {"schemaVersion", "id", "name", "status", "source", "version",
            "authentication", "deployment", "instructions"}
ALLOWED = REQUIRED | {"revision", "registration"}


class CatalogError(Exception):
    pass


def validate_manifest(m, root=ROOT):
    if not isinstance(m, dict) or not REQUIRED <= set(m) <= ALLOWED:
        raise CatalogError("Invalid manifest fields")
    if type(m["schemaVersion"]) is not int or m["schemaVersion"] != 1:
        raise CatalogError("Unsupported schema version")
    if not isinstance(m["id"], str) or not ID.fullmatch(m["id"]):
        raise CatalogError("Invalid integration ID")
    for key in ("name", "version"):
        if not isinstance(m[key], str) or not m[key].strip():
            raise CatalogError("Invalid " + key)
    if m["status"] not in ("recipe", "reference", "verified"):
        raise CatalogError("Invalid verification status")
    if not isinstance(m["source"], str) or not re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", m["source"]):
        raise CatalogError("Invalid source repository")
    if m["authentication"] not in ("personal-oauth", "native-oauth", "personal-binding"):
        raise CatalogError("Invalid authentication model")
    if m["deployment"] not in ("remote", "container", "reference-adapter"):
        raise CatalogError("Invalid deployment mode")
    if m["version"] == "remote":
        if m["id"] != "github":
            raise CatalogError("Unpinned source")
    elif not isinstance(m.get("revision"), str) or not SHA.fullmatch(m["revision"]):
        raise CatalogError("Pinned commit required")
    if "revision" in m and (not isinstance(m["revision"], str) or not SHA.fullmatch(m["revision"])):
        raise CatalogError("Invalid revision")
    expected = f"integrations/{m['id']}/README.md"
    if m["instructions"] != expected or not (root / expected).is_file():
        raise CatalogError("Missing or invalid instructions")
    if "registration" in m:
        cfg = m["registration"]
        if (m["id"] != "github" or m["authentication"] != "personal-oauth"
                or m["deployment"] != "remote" or not isinstance(cfg, dict)
                or cfg != EXPECTED or cfg.get("enabled") is not False):
            raise CatalogError("Unsupported or unsafe registration")
    return m


def load(root=ROOT):
    result = {}
    for path in sorted((root / "integrations").glob("*/manifest.json")):
        m = validate_manifest(json.loads(path.read_text(encoding="utf-8")), root)
        if path.parent.name != m["id"] or m["id"] in result:
            raise CatalogError("Manifest path or ID mismatch")
        result[m["id"]] = m
    if not result:
        raise CatalogError("Empty catalogue")
    return result


def plan(m, name=None):
    out = {k: v for k, v in m.items() if k != "registration"}
    if "registration" in m:
        name = name or m["id"]
        if not ID.fullmatch(name):
            raise CatalogError("Invalid server name")
        out["payload"] = {"name": name, "config": m["registration"]}
    return out


def normalize_hub(url):
    try:
        p = urllib.parse.urlsplit(url)
        port = p.port
    except ValueError:
        raise CatalogError("Invalid hub URL") from None
    if (not p.hostname or p.username or p.password or p.query or p.fragment
            or p.path not in ("", "/") or any(c.isspace() for c in url)):
        raise CatalogError("Use a hub origin, without credentials, path or query")
    if p.scheme != "https" and not (p.scheme == "http" and p.hostname in ("127.0.0.1", "::1", "localhost")):
        raise CatalogError("HTTPS required except on loopback")
    return url.rstrip("/")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise CatalogError("Redirect refused")


def api(origin, token, method, path, body=None):
    req = urllib.request.Request(origin + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"x-auth-token": token, "Accept": "application/json",
                 "Content-Type": "application/json"}, method=method)
    try:
        # Never forward a dashboard session token to a redirect or environment proxy.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        with opener.open(req, timeout=15) as response:
            data = response.read(1024 * 1024 + 1)
            if len(data) > 1024 * 1024:
                raise CatalogError("API response too large")
            parsed = json.loads(data)
            if not isinstance(parsed, dict) or parsed.get("success") is not True:
                raise CatalogError("API did not confirm success")
            return response.status
    except urllib.error.HTTPError as error:
        if method == "GET" and error.code == 404:
            return 404
        raise CatalogError(f"Dashboard returned HTTP {error.code}; inspect dashboard, do not retry writes blindly") from None
    except (urllib.error.URLError, TimeoutError, ValueError):
        raise CatalogError("Dashboard response failed or was invalid; inspect dashboard before retry") from None


def register(m, hub, name, apply=False, request=api, prompt=getpass.getpass, confirm=input):
    proposed = plan(m, name)
    if "payload" not in proposed:
        raise CatalogError("Use the documented integration-specific installation")
    origin = normalize_hub(hub)
    if not apply:
        return proposed
    token = prompt("Dashboard session token (hidden): ").strip()
    if not token or any(c in token for c in "\r\n"):
        raise CatalogError("Invalid dashboard token")
    name = proposed["payload"]["name"]
    if confirm(f"Type CREATE {name} to register a disabled private server: ") != f"CREATE {name}":
        raise CatalogError("Registration cancelled")
    if request(origin, token, "GET", "/api/servers/" + urllib.parse.quote(name, safe="")) != 404:
        raise CatalogError("Server already exists; refusing to overwrite")
    request(origin, token, "POST", "/api/servers", proposed["payload"])
    return {"created": name, "enabled": False, "visibility": "private", "next": "Verify in dashboard, then configure personal OAuth before enabling."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("list")
    p = sub.add_parser("plan")
    p.add_argument("id")
    p = sub.add_parser("register")
    p.add_argument("id")
    p.add_argument("--hub", required=True)
    p.add_argument("--name")
    p.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        catalog = load()
        if args.command == "validate":
            out = {"valid": True, "count": len(catalog)}
        elif args.command == "list":
            out = [{k: m[k] for k in ("id", "name", "status", "version")} for m in catalog.values()]
        else:
            if args.id not in catalog:
                raise CatalogError("Unknown integration")
            m = catalog[args.id]
            out = plan(m) if args.command == "plan" else register(m, args.hub, args.name or args.id, args.apply)
        print(json.dumps(out, indent=2))
    except (CatalogError, OSError, ValueError, EOFError) as error:
        print("Error: " + (str(error) if isinstance(error, CatalogError) else "invalid input or inaccessible file"), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
