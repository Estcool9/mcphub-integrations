# Overleaf Remote MCP Gateway

Keep the existing [overleaf-mcp-quickstart](https://github.com/Estcool9/overleaf-mcp-quickstart) as the single source of integration code. It wraps the unofficial [overleaf-web-mcp](https://github.com/mhmdaskari/overleaf-web-mcp). Use the pinned adapter revision 73cbf700c3ad2bb786147e8008953e6ea8685622.

## Standalone mode
Follow its README and server/Dockerfile for a stdio-capable host. A host must inject a private per-user session and isolate the process; a shared global cookie is not supported. Use the upstream login flow for local single-user operation.

## MCPHub mode
Read the adapter's [bridge instructions](https://github.com/Estcool9/overleaf-mcp-quickstart/blob/73cbf700c3ad2bb786147e8008953e6ea8685622/bridge/README.md). Build the bridge from source and configure an operator-owned hub URL, public hub origin and supported Overleaf origin. Replace example deployment settings with your own; do not blindly deploy a reference Compose file. Expose only approved HTTPS callback routes, keep the bridge private, install the launcher in the hub data directory and configure per-user encrypted credential bindings. The callback arrangement requires a compatible Overleaf deployment; do not promise seamless public Overleaf.com authorization without verifying it.

Verify two distinct test principals and project listings, session expiry, revocation, unauthorized denial, and process isolation. No project edits in smoke tests. To remove, disable the route, revoke only its own bindings and stop the bridge; retain backup according to your security policy. No duplicated source or separate fork of Overleaf tools is needed. Live compatibility against 1.3.8 pending.
