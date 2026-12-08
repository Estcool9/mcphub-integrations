# Maintenance and release

- Compare upstream releases daily or weekly. The fork's sync job should open a reviewable PR, not force-push over local patches. If a scheduled job is disabled on a fork, enable it explicitly in GitHub Actions.
- Review changelogs, security fixes, licenses and dependency changes. Reproduce fixes on clean upstream before porting them. Keep patch changes as small as possible.
- CI: validate catalogue/schema, run offline tests, typecheck and test upstream source when building the fork, smoke-test the exact candidate image, use isolated synthetic identities. Review container vulnerabilities, SBOM, provenance and image platform coverage.
- Publish immutable versioned/digest-addressable candidates; do not update a mutable stable tag until the exact image passes live integration and migration acceptance checks. Use GHCR packages with explicit public visibility only for reviewed generic code. Prefer least-privilege GITHUB_TOKEN and immutable action revisions. No credentials from operator infrastructure.
- Watchtower can follow a public stable image after its explicit opt-in. It does not validate schema migrations or roll back application data; backup and restore are still operator responsibilities.
- For deployment, record previous image digest, config/database snapshot and credentials encryption key backup (private), verify health and direct reads after switching, and restore previous image plus compatible data if migration fails. Never run two hubs against the same writable data directory.

See ROADMAP.md and docs/compatibility.md for gates.
