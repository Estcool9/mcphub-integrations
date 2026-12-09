# Roadmap

## Phase 1 — catalogue foundation
- [x] Define modular architecture, manifest format, documentation and safety contract.
- [x] Add offline plan/validate commands and explicit private, disabled GitHub registration.
- [x] Pin Google Workspace and Overleaf sources; add operator recipes.
- [x] Verify CI results and real registration against disposable MCPHub 1.3.8 and community revision 81822621 (including restart persistence).

## Phase 2 — verified integrations
- [x] Google: build pinned upstream Dockerfile and check CLI in isolation.
- [ ] Google: configure native OAuth HTTPS with test Google Cloud project; verify two distinct users, separate accounts, token refresh, revoke/reconnect, scopes and redirects.
- [x] Overleaf: build both images and test synthetic HTTP callbacks on the portability branch.
- [x] Overleaf: merge the adapter updates, update the reference pin and publish the English quickstart, with an operator-reported successful deployment and two distinct restricted identities observed.
- [ ] Overleaf: independently repeat complete two-account project-level isolation, expiry, revocation and compatibility checks. Keep manual and automatic modes in one repo.
- [ ] GitHub: compare official modern and legacy negotiation; test catalog discovery outage and permission denial; merge a disposable PR with expected HEAD SHA; verify exactly one write.
- [ ] Implement missing GitHub admin operations as a separately authenticated native MCP server, with per-operation schemas, least privilege, dry-run where meaningful and tests. No GitHub Actions workaround.
- [ ] Add further integrations only with maintainers and acceptance tests.

## Phase 3 — upstream-first gateway maintenance (fork only if required)
- [ ] Port production fixes to upstream TypeScript with regression tests (catalog transient failures, OAuth concurrency, atomic persistence). Remove patches already fixed upstream.
- [ ] Compare upstream 1.3.8 with patched candidate using isolated fixtures and real test accounts.
- [ ] Sync upstream releases via reviewed PRs; no forced overwrite. Keep upstream license and original agent instructions.
- [ ] Build amd64/arm64 images, scan dependencies and container, verify digest, generate SBOM and provenance; publish immutable candidate tags.
- [ ] Promote only verified images to stable; protect branch and promotion environment. Keep prior digest for rollback.
- [ ] Test Watchtower with disposable container, then rehearse backup/restore and approve production migration.

## Phase 4 — marketplace-first user experience
- [x] Audit the official Registry, native templates and current installation form; document existing GitHub, Workspace and Overleaf entries.
- [x] Provide a private, disabled native GitHub JSON template and bilingual instructions. Local isolated official-image integration check passed; confirm the CI matrix separately.
- [ ] Submit a focused upstream fix for positional registry arguments (separate from core reliability PR); verify other registry schemas before extending the installer.
- [ ] Publish a distinct adapter to the official Registry only after package ownership, release and live-account validation. Do not duplicate existing listings.
- [ ] Prefer official image after staged regression/compatibility checks; maintain the fork only while a confirmed core bug requires it.
- [ ] Add bilingual end-to-end quick starts, release notes, contributor templates and anonymous diagnostic export.

## One-URL acceptance (priority)
- [ ] Verify endpoint discovery/PKCE using the read-only OAuth preflight and record CI evidence.
- [ ] Google: real account selection, consent, link isolation, refresh/revoke/restart; preserve current endpoint and issuer.
- [x] Overleaf: opt-in self-hosted login and OAuth handoff without a separate visible hub account, implemented and reported working on one deployment.
- [ ] Overleaf: independently verify cross-user project denial and evaluate a generic upstream integration hook; keep the supported-host restriction explicit.
- [ ] Official MCPHub migration after the two routes are independent and core regressions are resolved.
