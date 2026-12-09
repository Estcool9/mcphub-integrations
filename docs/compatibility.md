# Compatibility matrix

Test evidence is revision-specific. Green CI is not a production readiness claim.

| Component | Baseline | Verified | Remaining |
| --- | --- | --- | --- |
| MCPHub upstream | v1.3.8 | Disposable Docker API registration and restart | Real OAuth/tool calls |
| GitHub official MCP | remote, no fixed version | Disabled/private registration, duplicate refusal, anonymous denial | Personal OAuth and disposable merge |
| Workspace MCP | v2.9.0, exact commit | Compose, Docker build, offline CLI | Live OAuth, refresh, two users |
| Overleaf adapter | Reference 618ed66a; matching community hub 97303544 | Both component builds, bridge health, 12 mocked tests, two distinct restricted bindings observed in a deployed instance, operator-reported successful login, portable Compose config validation | Independent two-user project isolation, expiry/revocation, fresh staging deployment and upstream review; no stock-hub automatic-mode support |
| Fork | candidate 81822621bf20f5596e3eb3dcf0dff87ad810976b | Focused tests, compilation, lint, isolated health, disposable API and restart | Latest revision full checks, merge, publishing, upgrade and rollback |

Evidence: [catalogue](https://github.com/Estcool9/mcphub-integrations/actions/runs/48015960080), [fork](https://github.com/Estcool9/mcphub/actions/runs/48015254115), [Overleaf](https://github.com/Estcool9/overleaf-mcp-quickstart/actions/runs/48015410664).

Acceptance requires actual evidence of tools/list and read-only calls, two-account isolation, credential expiry/reconnect, transient discovery errors, preserved disabled/denied tools, and safe mutation on disposable resources. Re-run after each relevant update. A 200 /health proves liveness only; a 401 without auth is expected, not proof of authorized invocation.

Overleaf reference evidence (2026-12-09): [verification record](https://github.com/Estcool9/overleaf-mcp-quickstart/blob/618ed66afbc3bdae4ee99f521045ee9179564cdc/docs/VERIFICATION.md). The matching hub consent correction passed 37 targeted tests and backend compilation. Results overlap earlier test suites; do not sum them as independent coverage. New public examples have passed syntax and Compose configuration checks with dummy values, not a complete fresh installation.
