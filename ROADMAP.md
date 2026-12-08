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
- [ ] Overleaf: merge branch, update pin and verify live callback and two independent principals on a supported test instance. Keep the two modes in one repo.
- [ ] GitHub: compare official modern and legacy negotiation; test catalog discovery outage and permission denial; merge a disposable PR with expected HEAD SHA; verify exactly one write.
- [ ] Implement missing GitHub admin operations as a separately authenticated native MCP server, with per-operation schemas, least privilege, dry-run where meaningful and tests. No GitHub Actions workaround.
- [ ] Add further integrations only with maintainers and acceptance tests.

## Phase 3 — gateway fork
- [ ] Port production fixes to upstream TypeScript with regression tests (catalog transient failures, OAuth concurrency, atomic persistence). Remove patches already fixed upstream.
- [ ] Compare upstream 1.3.8 with patched candidate using isolated fixtures and real test accounts.
- [ ] Sync upstream releases via reviewed PRs; no forced overwrite. Keep upstream license and original agent instructions.
- [ ] Build amd64/arm64 images, scan dependencies and container, verify digest, generate SBOM and provenance; publish immutable candidate tags.
- [ ] Promote only verified images to stable; protect branch and promotion environment. Keep prior digest for rollback.
- [ ] Test Watchtower with disposable container, then rehearse backup/restore and approve production migration.

## Phase 4 — user experience
- [ ] Propose catalogue metadata/installation UI to upstream; build a small optional UI only if upstream cannot support it.
- [ ] Add bilingual end-to-end quick starts, release notes, contributor templates and anonymous diagnostic export.
