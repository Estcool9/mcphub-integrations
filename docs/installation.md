# Installation

Start with an isolated MCPHub 1.3.8 instance and a separate test account. Follow [upstream installation](https://github.com/samanhappy/mcphub/tree/v1.3.8) for the gateway itself. Do not expose an unauthenticated dashboard. Back up existing data and encryption material securely before any migration.

## Offline plan
```sh
python3 scripts/catalog.py list
python3 scripts/catalog.py plan github
python3 scripts/catalog.py plan google-workspace
python3 scripts/catalog.py plan overleaf
```

The command outputs JSON with source, install instructions and, where supported, a proposed API payload. No network request is performed.

## Explicit GitHub registration
```sh
python3 scripts/catalog.py register github --hub https://hub.example.org --name github
```
Without `--apply`, this remains offline. With `--apply`, the command prompts for a dashboard session token (not a GitHub PAT) and the literal confirmation `CREATE github`, checks that the name is absent and creates a disabled private entry. For a test hub on loopback, HTTP is allowed only on loopback. Redirects are rejected. The command uses `x-auth-token`; verify the installed gateway accepts that dashboard authentication header. It never writes secrets to disk, prints raw API responses, replaces entries or enables them. On an ambiguous POST error, inspect the dashboard; never blindly replay the write.

Open the dashboard, complete the provider's personal OAuth configuration for the official full-tool endpoint `/mcp/x/all` and authorize the desired account. Enable the server after checking visibility and intended grants. Confirm read-only discovery and invocation. Do not expose write tools to unintended callers. For Google/Overleaf, follow the linked integration instructions; the API installer intentionally refuses registration until their auth adapters are tested.

## Removal
Disable the specific server in the dashboard first. Verify all routes/groups and consumers. Revoke that integration's authorization through its provider if appropriate; then remove the server and its dedicated service only after an administrator approves. Keep backups private. Do not delete shared volumes.
