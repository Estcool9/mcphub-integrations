# Handover

## Initial foundation (2026-12-08)

MCPHub upstream release target v1.3.8 (commit 68bddaa9272e2ab558efb965cee5d10b2694116a); Google Workspace v2.9.0 (commit 175571232c6921a396b2dc76c975667732f7f7dc); Overleaf adapter commit 73cbf700c3ad2bb786147e8008953e6ea8685622. Sources were checked via GitHub. See manifests.

This commit contains a planner, catalogue, tests and docs. Live OAuth, API registration, images, CI and production migration are separate acceptance gates. Do not mark the gates complete based on this document. Read the latest CI runs and append dated evidence after testing. No private infrastructure is required or included.

Next task: run offline tests, then provision an isolated MCPHub 1.3.8 test instance and validate a private disabled GitHub registration. Follow ROADMAP.md. Do not use production accounts. The fork should keep original AGENTS.md and add its own community handover.

## Evidence

Catalogue commit 9fa94686478e1e6745c65347f37c6132ada68aeb: 13/13 offline Python tests succeeded on a fresh clone; [CI run](https://github.com/Estcool9/mcphub-integrations/actions/runs/48012420102) passed, including Compose configuration. Subsequent change adds explicit encrypted disk storage for native Google OAuth and account-selection consent; re-run CI. Live Google credentials and migration checks remain pending.
