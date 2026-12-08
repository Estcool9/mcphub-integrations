# Compatibility matrix

Test evidence is revision-specific. Green CI is not a production readiness claim.

| Component | Baseline | Verified | Remaining |
| --- | --- | --- | --- |
| MCPHub upstream | v1.3.8 | Disposable Docker API registration and restart | Real OAuth/tool calls |
| GitHub official MCP | remote, no fixed version | Disabled/private registration, duplicate refusal, anonymous denial | Personal OAuth and disposable merge |
| Workspace MCP | v2.9.0, exact commit | Compose, Docker build, offline CLI | Live OAuth, refresh, two users |
| Overleaf adapter | candidate 73d146674ab37c3e5fc441bdfca78332cc094e4e | Both Docker builds, bridge health, synthetic HTTP callback identity checks | Merge, update pin, live browser callback and two users |
| Fork | candidate 81822621bf20f5596e3eb3dcf0dff87ad810976b | Focused tests, compilation, lint, isolated health, disposable API and restart | Latest revision full checks, merge, publishing, upgrade and rollback |

Evidence: [catalogue](https://github.com/Estcool9/mcphub-integrations/actions/runs/48015960080), [fork](https://github.com/Estcool9/mcphub/actions/runs/48015254115), [Overleaf](https://github.com/Estcool9/overleaf-mcp-quickstart/actions/runs/48015410664).

Acceptance requires actual evidence of tools/list and read-only calls, two-account isolation, credential expiry/reconnect, transient discovery errors, preserved disabled/denied tools, and safe mutation on disposable resources. Re-run after each relevant update. A 200 /health proves liveness only; a 401 without auth is expected, not proof of authorized invocation.
