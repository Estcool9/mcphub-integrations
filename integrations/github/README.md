# GitHub (official remote MCP)

The full official remote GitHub MCP catalogue is available at `https://api.githubcopilot.com/mcp/x/all` (Streamable HTTP). The [official remote server documentation](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md) distinguishes this endpoint from the smaller default catalogue at `https://api.githubcopilot.com/mcp/`. The installer creates a **disabled, private** entry with personal OAuth, not a shared PAT. Configure the supported OAuth client and callback on the Hub; authenticate individually, verify the granted scopes, then enable the entry.

For an existing personal connection, an administrator can edit its upstream URL in the MCPHub dashboard. Preserve ownership, visibility and policy; reconnect through the provider if the old token or resource audience no longer applies. Do not copy tokens or switch an existing connection to shared credentials. This recipe does not edit an existing live server.

"All" means all tools actually offered by the official endpoint to the authenticated user and client, not all GitHub REST API operations or unlimited account permissions. GitHub policy, organization restrictions, repository permissions and client-side approval requirements continue to apply. Do not mark write operations as read-only or route them through another tool to bypass approval.

## Official container option

The upstream project also publishes `ghcr.io/github/github-mcp-server`. The [official server configuration](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md) supports `GITHUB_TOOLSETS=all` for the local server. Local stdio runs per invocation; a long-running remote transport requires its documented configuration and separate user isolation. Watchtower does not update GitHub's hosted remote MCP service or an ephemeral stdio process; update a local image only under a reviewed, supported deployment model.

## Pull requests

List PRs in the intended repository, inspect diff and review/check status, exclude drafts and conflicts, and merge only the reviewed head SHA using the official merge tool. No forced merges, protection changes or blind retries. Use native GitHub auto-merge/merge queue if the repository supports them and the maintainer configures required checks. ChatGPT's own confirmations are separate from MCPHub and GitHub OAuth.

The actual disposable Hub registration and restart checks use the full endpoint URL. They do not prove live provider authentication, discovery or write permission. Verify read-only listing, two-account isolation, and a disposable PR merge before claiming live acceptance. Any missing administration operation remains a separately reviewed integration, not a way around client controls.
