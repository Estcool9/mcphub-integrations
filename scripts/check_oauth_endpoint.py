#!/usr/bin/env python3
"""Read-only preflight for a configured, OAuth-protected remote MCP URL.

No credentials, registration, consent, token requests or tool invocation.
This is not a full OAuth or multi-tenant acceptance test.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

MAX_BODY = 128 * 1024


class CheckError(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def https_url(value):
    if not isinstance(value, str):
        raise CheckError("Expected HTTPS URL")
    try:
        p = urllib.parse.urlsplit(value)
        if p.scheme != "https" or not p.hostname or p.username or p.password or p.query or p.fragment:
            raise CheckError("Expected HTTPS URL without userinfo, query or fragment")
        port = p.port or 443
    except ValueError:
        raise CheckError("Malformed HTTPS URL") from None
    return (p.hostname.lower(), port)


def well_known(issuer, name):
    p = urllib.parse.urlsplit(issuer)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, "/.well-known/" + name + p.path.rstrip("/"), "", ""))


def request(url, body=None):
    https_url(url)
    headers = {"Accept": "application/json, text/event-stream"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers)
    opener = urllib.request.build_opener(NoRedirect(), urllib.request.ProxyHandler({}))
    try:
        response = opener.open(req, timeout=10)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        if 300 <= response.status < 400:
            raise CheckError("Unexpected HTTP redirect")
        raw = response.read(MAX_BODY + 1)
        if len(raw) > MAX_BODY:
            raise CheckError("Response exceeds preflight size limit")
        return response.status, response.headers, raw


def metadata(fetch, url):
    status, _, raw = fetch(url)
    if status != 200:
        raise CheckError("Metadata endpoint did not return HTTP 200")
    try:
        doc = json.loads(raw)
    except (ValueError, UnicodeError):
        raise CheckError("Invalid metadata JSON") from None
    if not isinstance(doc, dict):
        raise CheckError("Metadata must be an object")
    return doc


def check(endpoint, issuer, fetch=request):
    origin = https_url(endpoint)
    https_url(issuer)
    init = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-11-25", "capabilities": {},
                   "clientInfo": {"name": "oauth-preflight", "version": "1"}},
    }).encode()
    status, headers, _ = fetch(endpoint, init)
    challenge = headers.get("WWW-Authenticate", "")
    if status != 401 or not re.search(r"(?:^|,\s*)Bearer\b", challenge, re.I):
        raise CheckError("Anonymous initialize must return HTTP 401 with Bearer challenge")
    match = re.search(r'resource_metadata\s*=\s*"([^"]+)"', challenge, re.I)
    resource_url = match.group(1) if match else well_known(endpoint, "oauth-protected-resource")
    if https_url(resource_url) != origin:
        raise CheckError("Unexpected resource metadata origin; review routing manually")
    resource = metadata(fetch, resource_url)
    if resource.get("resource") != endpoint:
        raise CheckError("Protected resource is not the exact MCP URL")
    servers = resource.get("authorization_servers")
    if not isinstance(servers, list) or issuer not in servers:
        raise CheckError("Expected issuer is not advertised")
    auth = metadata(fetch, well_known(issuer, "oauth-authorization-server"))
    if auth.get("issuer") != issuer:
        raise CheckError("Authorization issuer mismatch")
    for field in ("authorization_endpoint", "token_endpoint"):
        https_url(auth.get(field))
    if "S256" not in auth.get("code_challenge_methods_supported", []):
        raise CheckError("PKCE S256 not advertised")
    if "code" not in auth.get("response_types_supported", []):
        raise CheckError("Authorization code response not advertised")
    if "authorization_code" not in auth.get("grant_types_supported", []):
        raise CheckError("Authorization code grant not advertised")
    if auth.get("registration_endpoint"):
        https_url(auth["registration_endpoint"])
    return {"anonymous_initialize": 401, "resource_exact": True,
            "issuer_exact": True, "pkce_s256": True, "authorization_code": True,
            "dynamic_registration_advertised": bool(auth.get("registration_endpoint")),
            "refresh_grant_advertised": "refresh_token" in auth.get("grant_types_supported", [])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("endpoint")
    parser.add_argument("--issuer", required=True, help="Expected authorization issuer (exact)")
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.endpoint, args.issuer), indent=2))
    except CheckError as error:
        print("FAIL:", error, file=sys.stderr)
        return 1
    except Exception as error:
        print("FAIL:", type(error).__name__, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
