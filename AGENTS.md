# Agent instructions

## Start here
1. Read README.md, ROADMAP.md, docs/architecture.md, docs/compatibility.md and SECURITY.md.
2. Check current git status, current branch and recent commits. Read the integration manifest and README before changes.
3. Pick one bounded task from ROADMAP.md; do not mark it complete until its acceptance checks run. Record unfinished work and evidence in docs/HANDOVER.md.

## Marketplace-first policy
- Use the existing MCPHub Market / official MCP Registry and native template import before adding custom installer code. Read docs/marketplace.md. Do not create a second marketplace or require the fork for a connector install.
- Prefer official images and upstream PRs; keep any fork-only production exception temporary and evidence-based. Registry metadata and local package installation do not establish multi-user OAuth isolation.

## Source of truth
- MCPHub upstream: https://github.com/samanhappy/mcphub; initial target tag v1.3.8. Use versioned upstream docs/API, not guesses about fields.
- Fork: https://github.com/Estcool9/mcphub. Preserve upstream license and instructions; do not duplicate hub source here.
- Google: https://github.com/taylorwilsdon/google_workspace_mcp, v2.9.0. Preserve native OAuth and separate Google identities.
- Overleaf adapter: https://github.com/Estcool9/overleaf-mcp-quickstart, pinned revision in the manifest. Underlying tools: mhmdaskari/overleaf-web-mcp. Do not fork the same code into two products.

## Development contract
- Python 3.11+ stdlib for the planner. Keep manifest schema and validator in sync. No shell evaluation of manifest fields, arbitrary package install, hidden side effects, or arbitrary HTTP proxy.
- Never overwrite a server automatically. Registration creates disabled/private entries through the documented API. An explicit administrator activates and authenticates each connector.
- Do not use global credentials or pass a caller's token to unrelated destinations. Never log request bodies, raw upstream errors, OAuth tokens, cookies, client secrets or credential files. No live personal data in tests.
- No host Docker socket, broad network bypass, relaxed OAuth, or automatic replays of non-idempotent tools. Do not use CI as a substitute for missing native MCP functionality.
- Run `python3 scripts/catalog.py validate` and `python3 -m unittest discover -s tests -v`. For container changes, render Compose with dummy variables and build/smoke-test in isolation. Record exact image digests, test results and limitations. A mock success is not a live OAuth result.
- Use small PRs, preserve upstream behavior, document migration and rollback, keep English/French quick starts aligned. Review dependency and image provenance. Do not publish stable tags before compatibility and security gates pass.

## Release / deployment
Treat public repository changes and production deployment separately. Never copy a private settings file, logs, or HomeLab addresses into this repository. Do not modify real accounts or production services during CI. Production migration requires a verified backup, a separate staging instance with test identities, real read-only MCP calls, rollback rehearsal and operator approval. If blocked by authorization, document the blocker, do not bypass it.
