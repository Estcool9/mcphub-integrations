# Compatibility matrix

Target baselines are source-reviewed, not automatically verified.

| Component | Baseline | Offline checks | Live acceptance |
| --- | --- | --- | --- |
| MCPHub | v1.3.8 | source/API reviewed | isolated full integration pending |
| GitHub official MCP | remote, no fixed version | payload tests | personal OAuth and disposable merge pending |
| Workspace MCP | v2.9.0, exact commit | recipe source reviewed | image build, OAuth, refresh, two users pending |
| Overleaf adapter | pinned commit | docs reviewed | independent image/bridge and two users pending |
| Fork | community candidate | upstream tests required | candidate upgrade and rollback pending |

Acceptance requires actual evidence of tools/list and read-only calls, two-account isolation, credential expiry/reconnect, transient discovery errors, preserved disabled/denied tools, and safe mutation on disposable resources. Re-run after each relevant update. A 200 /health proves liveness only; a 401 without auth is expected, not proof of authorized invocation.
