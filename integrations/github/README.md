# GitHub (official remote MCP)

Use https://api.githubcopilot.com/mcp/ with Streamable HTTP. Register a disabled private entry using the planner or dashboard. Configure the provider's supported personal OAuth client settings (and callback URL) in the dashboard. Verify personal OAuth support and consent for your GitHub account; do not silently fall back to a shared token. Read the [official GitHub MCP documentation](https://github.com/github/github-mcp-server) for supported authentication and tools. Do not assume remote tool versions or permissions are fixed.

Read-only checks: list PRs, read a PR, list workflows, list releases. In a disposable test repository, verify authorized merge with expected head SHA and verify the resulting merge exactly once. Native administration extension is planned, not implemented. See docs/installation.md.
