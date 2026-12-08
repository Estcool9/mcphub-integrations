# Architecture

```mermaid
flowchart TD
  Client[MCP clients] --> Hub[MCPHub gateway]
  Client --> Google[Native Google OAuth endpoint]
  Hub --> GitHub[Official GitHub MCP]
  Hub --> Overleaf[Per-user Overleaf stdio runtime]
  Bridge[Overleaf auth bridge] --> Hub
  Hub --> Store[Gateway configuration and encrypted bindings]
  Google --> GStore[Independent Google credential storage]
  Catalogue[Optional integration catalogue] -. admin reviewed registration .-> Hub
```

The catalogue is not an authorization server or proxy. Keep MCPHub's core, Google Workspace, Overleaf and future extensions independently versioned. Google native OAuth is the preferred initial route; a hub-routed personal OAuth option requires separate compatibility tests. Overleaf retains its standalone launcher and the existing hub-specific bridge in the original repository. The native GitHub MCP is unchanged; administrative additions belong in a separate MCP server. Avoid a monolith and avoid a mandatory Docker socket.

This is a distribution blueprint, not a claim that the fork already ships these integrations. Use the official gateway until a patched candidate has passed migration gates.
