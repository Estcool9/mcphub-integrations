# Google Workspace (native OAuth, optional independent service)

The compose recipe builds the upstream v2.9.0 Dockerfile at the exact reviewed commit. It uses a separate container and a persistent credentials volume. No MCPHub modification or shared OAuth grant is required. The initial services are Gmail, Drive and Calendar in read-only mode. This is a build recipe, not a published or verified image.

1. Copy .env.example to .env in this directory; set restrictive permissions (`chmod 600 .env`). Create your own Google Cloud project and OAuth client, enable only the intended APIs, and follow the [upstream deployment docs](https://workspacemcp.com/docs/deployment) for the exact external URL, authorized redirect URI, consent screen, and credential-store setup. Use HTTPS at your reverse proxy.
2. Run `docker compose --profile google-workspace config --quiet` and `docker compose --profile google-workspace up -d --build`. The service binds to loopback only; use a trusted HTTPS reverse proxy. Do not expose the port directly.
3. Check `curl --fail http://127.0.0.1:8000/health`. Connect the native HTTPS MCP endpoint in your client and authorize in the browser. Confirm anonymous access denied and list calendars for two independent test accounts. Do not assume health is sufficient.
4. Only after separately validating personal OAuth/resource audience through the hub, optionally register a hub route. Do not forward generic Authorization or Cookie headers, or reuse a shared hub account.
5. For upgrade, review the new upstream release/commit, back up the credential volume privately, rebuild on staging, verify scopes, token refresh and rollback. `docker compose --profile google-workspace stop` stops the service without deleting credentials. Never use down -v for routine upgrades.

Upstream source: https://github.com/taylorwilsdon/google_workspace_mcp/tree/175571232c6921a396b2dc76c975667732f7f7dc. Google verification requirements and service terms apply. No credentials are included here. Live tests pending.
