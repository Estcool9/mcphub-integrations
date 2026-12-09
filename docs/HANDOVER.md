# Handover

## Initial foundation (2026-12-08)

MCPHub upstream release target v1.3.8 (commit 68bddaa9272e2ab558efb965cee5d10b2694116a); Google Workspace v2.9.0 (commit 175571232c6921a396b2dc76c975667732f7f7dc); Overleaf adapter commit 73cbf700c3ad2bb786147e8008953e6ea8685622. Sources were checked via GitHub. See manifests.

This commit contains a planner, catalogue, tests and docs. Live OAuth, API registration, images, CI and production migration are separate acceptance gates. Do not mark the gates complete based on this document. Read the latest CI runs and append dated evidence after testing. No private infrastructure is required or included.

Next task: run offline tests, then provision an isolated MCPHub 1.3.8 test instance and validate a private disabled GitHub registration. Follow ROADMAP.md. Do not use production accounts. The fork should keep original AGENTS.md and add its own community handover.

## Evidence

Catalogue commit 9fa94686478e1e6745c65347f37c6132ada68aeb: 13/13 offline Python tests succeeded on a fresh clone; [CI run](https://github.com/Estcool9/mcphub-integrations/actions/runs/48012420102) passed, including Compose configuration. Subsequent change adds explicit encrypted disk storage for native Google OAuth and account-selection consent; re-run CI. Live Google credentials and migration checks remain pending.

## Additional integration checks (2026-12-08)

- Google persistent storage Compose validation passed: https://github.com/Estcool9/mcphub-integrations/actions/runs/48013973755.
- MCPHub candidate 81822621bf20f5596e3eb3dcf0dff87ad810976b passed focused tests, TypeScript, lint and isolated Docker health: https://github.com/Estcool9/mcphub/actions/runs/48015254115.
- Overleaf adapter candidate 73d146674ab37c3e5fc441bdfca78332cc094e4e passed synthetic HTTP identity tests and both Docker builds: https://github.com/Estcool9/overleaf-mcp-quickstart/actions/runs/48015410664. The catalogue still pins the previous main revision until the portability PR is merged.
- This catalogue change adds a real isolated dashboard API registration check against both the upstream baseline and the candidate, including denial of anonymous dashboard requests, duplicate rejection and restart persistence; it also builds the pinned Workspace image. Inspect CI results before claiming success. No provider OAuth consent is simulated as a real login.

The repository review/merge operations remain gated by the GitHub confirmation interface. The candidate builds are not stable publication or a production rollout.

## Verified integration evidence

[Catalogue CI run 48015960080](https://github.com/Estcool9/mcphub-integrations/actions/runs/48015960080) passed all jobs for commit 2531a58d505188dd8f55dae6071d36603f5de7da. This verifies disabled/private personal-OAuth GitHub entry registration using the actual dashboard API, duplicate refusal, anonymous denial and restart persistence on disposable containers for upstream v1.3.8 and fork revision 81822621bf20f5596e3eb3dcf0dff87ad810976b. It also builds the exact Workspace v2.9.0 image and imports its CLI without network. This does not verify provider OAuth, real tool calls, live account separation, package publication or production migration.

The Overleaf portability branch revision 73d146674ab37c3e5fc441bdfca78332cc094e4e passed both image builds, bridge health, runtime checks and synthetic HTTP callback tests ([run 48015410664](https://github.com/Estcool9/overleaf-mcp-quickstart/actions/runs/48015410664)). The existing main pin remains unchanged until review/merge. Do not equate synthetic identities with provider-authenticated isolation.

MCPHub branch revision 063f34646e0ac939b17c93e070ffa7fb3c39f9e6 adds safe personal OAuth error classification; focused tests, including upstream OAuth concurrency, compilation and lint passed ([run 48016140314](https://github.com/Estcool9/mcphub/actions/runs/48016140314)); check its image job separately. Review and merge both topic branches before launching candidate publication. No stable image or production migration is authorized by CI alone.

## Official GitHub full-tool catalogue (2026-12-08)

The registration manifest now uses the documented GitHub remote full-tool endpoint `https://api.githubcopilot.com/mcp/x/all`. Offline tests and disposable API checks cover the updated exact URL. No live MCPHub server or ChatGPT plugin permission was changed; existing connections require an administrator to update the endpoint and verify individual consent. All existing access controls remain in effect. See integrations/github/README.md for migration and the official image alternative.

## Marketplace-first decision (2026-12-08)

Inspected upstream v1.3.8 at 68bddaa9272e2ab558efb965cee5d10b2694116a and queried the official Registry: GitHub, Overleaf Web MCP 1.5.0, and Taylor Wilsdon workspace-mcp 2.7.1 are already indexed. PyPI has workspace-mcp 2.9.0. The official registry install form mishandles positional package arguments (Overleaf serve), so the guide documents correction; a focused upstream change is a follow-up. Native template import supports disabled/private personal OAuth and skips existing names. Added a GitHub template and CI exercise of the real native import endpoint (including duplicate and restart checks); verify the new CI before claiming it passed. See docs/marketplace.md. The catalogue is now an optional compatibility/deployment guide, not a second registry; official MCPHub is the default target. No public registration, live OAuth, or production switch is claimed.

### Native import evidence

Revision 6757eb9f79c8b30d72f4ff7536f166fe76a3cdb0: 14 offline tests passed and the actual template import, duplicate skip and restart persistence succeeded on a disposable `samanhappy/mcphub:1.3.8` container. It ran without network, real credentials or production mounts and was removed. The hosted MCPHub Registry supports reviewed community submissions after sign-in; official MCP Registry uses its separate namespace publisher. No submission yet. No production service was replaced.

## One-URL architecture (2026-12-08)

Added docs/one-url.md, a read-only OAuth endpoint preflight and seven unit tests. The checker does not register clients or use credentials. The target is direct Google/Overleaf OAuth with official Hub optional. Existing bridge is not a standalone remote OAuth server; require supported provider identity integration and live acceptance before replacement. Verify CI and run the preflight against operator-owned endpoints; never publish private addresses or session data.

## 2026-12-09 — self-hosted Overleaf automatic linking

The operator reported successful operation after the coordinated provisioning and consent fixes. Reference pin updated to 618ed66afbc3bdae4ee99f521045ee9179564cdc; [installation guide](https://github.com/Estcool9/overleaf-mcp-quickstart/blob/618ed66afbc3bdae4ee99f521045ee9179564cdc/docs/QUICKSTART-MCPHUB.md). The matching hub correction is 97303544f00140b673ccdccd3c8b61dfc823c473; bridge auth/consent pair 49b706fd4466501a2eb452aa92f63403ba9d9dc7. Public checkout passed 12 bridge unit tests, Python/shell/JSON syntax and both Docker Compose configuration checks using dummy values. Documentation only in this catalogue; no deployment changes, no automatic registration, no stable or official marketplace publication. Independent end-to-end isolation checks remain outstanding. Keep status reference and do not duplicate the existing upstream Registry listing.
