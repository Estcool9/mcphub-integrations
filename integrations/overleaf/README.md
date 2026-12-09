# Overleaf Remote MCP Gateway

The [Overleaf Remote MCP Gateway](https://github.com/Estcool9/overleaf-mcp-quickstart) remains the single source of the integration code. It wraps the independent, unofficial [overleaf-web-mcp](https://github.com/mhmdaskari/overleaf-web-mcp) tools package.

**[Self-hosted multi-user installation guide](https://github.com/Estcool9/overleaf-mcp-quickstart/blob/618ed66afbc3bdae4ee99f521045ee9179564cdc/docs/QUICKSTART-MCPHUB.md)**

## Choose a mode

- **Local / personal:** install the upstream stdio server from the existing registry or use its local login instructions. No community fork is required.
- **Manual shared-host linking:** an operator provisions individual MCPHub accounts and uses the compatible bridge with a separate binding and process per user.
- **Automatic shared self-hosted Overleaf:** use the matching community MCPHub fork and the reference adapter. Users sign in with their own Overleaf accounts and approve OAuth through one remote connector URL, such as `https://mcp.example.org/mcp/overleaf`. The hub creates a restricted identity without opening public registration.

Automatic linking requires a self-hosted Overleaf HTTPS origin and reverse proxy controlled by the operator, a single MCPHub JSON/file-mode instance and the matching source builds. It is not a native OAuth integration for Overleaf.com.

## Reference versions and setup

The catalogue pins adapter revision [618ed66a](https://github.com/Estcool9/overleaf-mcp-quickstart/tree/618ed66afbc3bdae4ee99f521045ee9179564cdc). The guide identifies the matching authentication/consent source pair and includes generic Compose and server configuration examples. Follow that guide instead of copying an existing deployment. Protect secrets, preserve credentials and verify the private provisioning channel and resource scope.

The operator reported a working installation after the 2026-12-09 consent update. The reference deployment observed two separate restricted identities with two personal encrypted bindings. The 12 bridge tests and Compose configuration checks passed on the updated public checkout. Independent end-to-end account and project isolation checks remain a requirement for each new deployment. Official MCPHub v1.3.8 compatibility is not claimed for automatic mode.

## Acceptance and removal

Verify each user's own read-only project listings and deny other resources; test reconnect, expiry, revocation and rollback. No project edits in initial smoke tests. To remove the adapter, disable its route and automatic mode, revoke only the intended users' grants or bindings, and stop the bridge after preserving the backup. Do not remove unrelated accounts or replace the hub's data.

This is a community reference adapter, not a second registry entry, stable release, or officially accepted upstream integration.
