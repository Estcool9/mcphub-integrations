# MCPHub Integrations

Marketplace-first compatibility recipes and an optional, dependency-free installation planner for [MCPHub](https://github.com/samanhappy/mcphub). Optional integrations, independent service lifecycles, private-by-default registration, and reproducible verification.

[Français](README.fr.md) · [Agent handover](AGENTS.md) · [Roadmap](ROADMAP.md) · [Fork](https://github.com/Estcool9/mcphub)

**Status: development / pre-release.** The catalogue and planner are implemented; an authenticated integration is supported only after the checks in the compatibility matrix pass. No credentials, private deployment inventory or production data belong here.

## Quick start (official MCPHub)

**No fork or additional marketplace is required.** Start with [the native Marketplace guide](docs/marketplace.md). For GitHub, [download the native JSON template](templates/github-personal.json) and import it in **Groups → Import template**. Configure your own OAuth before enabling. Google Workspace and Overleaf have existing official-registry entries; shared OAuth deployments need their own validated recipes. For optional automatic multi-user linking on self-hosted Overleaf, see the [dedicated community guide](integrations/overleaf/README.md).

## Optional operator CLI

Requirements: Python 3.11+; Docker Compose v2 for container recipes. Use MCPHub 1.3.8 as the initial compatibility target.

```sh
git clone https://github.com/Estcool9/mcphub-integrations.git
cd mcphub-integrations
python3 scripts/catalog.py validate
python3 scripts/catalog.py list
python3 scripts/catalog.py plan github
python3 scripts/catalog.py plan google-workspace
python3 scripts/catalog.py plan overleaf
python3 -m unittest discover -s tests -v
```

The planner is offline and never installs software. For GitHub only, an optional API registration command creates a **disabled, private** entry after prompting for a dashboard token and an explicit confirmation; it refuses to overwrite an existing entry. Follow the [installation guide](docs/installation.md) to activate and authenticate it. Google and Overleaf require distinct browser authentication and are deliberately not auto-registered.

| Integration | Deployment | Status |
| --- | --- | --- |
| [GitHub](integrations/github/README.md) | Official remote MCP, personal OAuth | Registration recipe |
| [Google Workspace](integrations/google-workspace/README.md) | Independent native OAuth server | Pinned Docker build recipe |
| [Overleaf](integrations/overleaf/README.md) | Personal stdio or optional automatic linking with the community fork | Operator-tested reference adapter |

See [compatibility](docs/compatibility.md), [architecture](docs/architecture.md), [security](SECURITY.md), [maintenance](docs/maintenance.md) and [contributing](CONTRIBUTING.md). This project is independent, not affiliated with MCPHub, Google, GitHub or Overleaf. Each upstream component retains its own license and terms. New code here is MIT-licensed.

No automatic writes to remote repositories, account data or existing MCPHub configurations. CI for this project is not a substitute for missing MCP operations.

### One-URL remote connectors

See [the definitive one-URL architecture and read-only OAuth preflight](docs/one-url.md). Existing native marketplace remains the default; no second gateway or mandatory fork.
