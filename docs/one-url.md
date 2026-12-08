# One URL per connector: definitive target

The user should enter a single HTTPS Streamable HTTP MCP URL, follow the normal provider sign-in and return to the client with an individual authorization. This is the target for compatible remote MCP clients, not a claim that all providers implement OAuth or that every client supports it.

| Component | Role |
| --- | --- |
| Official MCPHub | Optional aggregation, other servers, management and existing Market. No custom provider-specific code required in the target. |
| GitHub | Official hosted MCP endpoint, provider OAuth and existing permissions. |
| Google Workspace | Independent Workspace MCP service with provider OAuth, account selection and durable encrypted user-specific grants. |
| Overleaf | Independent remote integration using the existing upstream tools and per-user launcher. Requires a supported, operator-authorized provider identity integration. |
| HTTPS reverse proxy | Keep the stable public resource URLs, exact metadata/resource identifiers and current working issuer identities. |

## User experience

- Google: add the URL, choose a Google account on Google's own site, consent, return to the client. A provider may require account eligibility or admin consent. Each link has its own identity.
- Overleaf: add the URL, sign in on the real configured Overleaf instance (including its usual SSO/2FA), authorize the connection, return to the client. No visible extra hub account. Never ask users to paste passwords, cookies or access tokens into an MCP client or gateway.
- The operator configures the services once. The client handles OAuth discovery, PKCE and consent. The reverse proxy is routing, not an authorization server.

## Overleaf migration boundary

The current portable adapter is a stdio launcher and a Hub-specific reference bridge, not an autonomous remote OAuth server. Existing deployments may use additional Hub-specific auto-link logic. Keep such deployments running until a supported identity integration and independent remote transport have been validated. Use a standard OAuth implementation (SDK or established provider), not custom token generation or credential forwarding. Overleaf Web MCP is unofficial and browser-session based, not a native Overleaf OAuth API. A self-hosted operator can install supported first-party authentication integration; no assumption that a third-party hosted Overleaf instance permits installing a callback. For local single-user operation, use the existing upstream package. Do not copy private deployment code or session data to public repositories.

## Acceptance

1. Preserve existing public MCP URLs. Treat any issuer, resource or client registration change as an OAuth migration that may require fresh consent. Never silently reinterpret existing tokens.
2. Run the read-only preflight for each endpoint, with the expected configured issuer:

```sh
python3 scripts/check_oauth_endpoint.py https://mcp.example.org/mcp/googleworkspace --issuer https://workspace.example.org/
python3 scripts/check_oauth_endpoint.py https://mcp.example.org/mcp/overleaf --issuer https://overleaf-auth.example.org/
```

This checks anonymous initialize denial, exact resource/issuer, authorization code and PKCE metadata. It intentionally does not authenticate, register clients, invoke tools, or establish that a grant or user isolation works. Review failures; do not disable authorization to make a preflight pass.
3. In staging, use two independent test users and a supported OAuth client. Test fresh URL-only registration, browser sign-in, authorization callback, valid and denied tool calls, cross-user access denial, expiry/refresh, revocation and restart.
4. For Overleaf, prove the identity association and runtime isolation with two distinct test accounts. For Google, verify selected account, multiple links, correct principal and scopes. Do not grant broader permissions merely to pass tests.
5. Roll out only after verified backup, restore rehearsal and live acceptance. Keep older image/digest and prior route configuration until stable. Publish versioned images, then optionally enable an updater. No general-purpose Docker socket or provider-specific fork of the Hub is needed for the target.

See the [Overleaf adapter](https://github.com/Estcool9/overleaf-mcp-quickstart), [Workspace upstream](https://github.com/taylorwilsdon/google_workspace_mcp), [MCP authorization specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) and [marketplace guide](marketplace.md).
