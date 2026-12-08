# Troubleshooting

| Symptom | First checks |
| --- | --- |
| tools/list fails intermittently | HTTP status, negotiated protocol, upstream health, discovery latency and caller-specific auth. Distinguish discovery failure from unknown tool. |
| 401 | Check intended issuer, resource audience, callback and expiry; reauthorize using supported flow. |
| 403 | Check permissions and visibility. Do not retry or relax policy. |
| 404 | Verify actual MCP path and provider metadata; do not disable auth or blindly retry. |
| 429 | Respect Retry-After; reduce concurrency. |
| Lost write result | Read actual state before any new action. Never automatically repeat a merge or other mutation. |
| Config invalid | Stop writes; recover from verified backup; preserve evidence and keys. |

Record timestamp, version, route label, status category, attempt count and latency. Redact request URLs containing credentials, arguments/results, account identifiers and secrets. Test a read-only operation with authorized test credentials. Legacy negotiation is an opt-in compatibility test only, never a security bypass.
