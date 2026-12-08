# Marketplace first / Installation sans fork

Use the official MCPHub image by default. The project already integrates the public MCP Registry and a local catalogue. This repository provides recipes for gaps (authentication, isolated services, migration and compatibility), not another marketplace. The fork is a contribution/test branch and an optional temporary bridge for verified core bugs, not a requirement for installation.

## 1. Find an existing integration

The three tabs are distinct: **MCPHub Registry** is the hosted community catalogue at https://www.mcphub.app/registry (including indexed official entries and reviewed community submissions); **Local Installation (MCPM)** reads the bundled servers.json catalogue; **Registry (Official)** queries registry.modelcontextprotocol.io. Use the existing catalogues before creating a new listing. The hosted MCPHub Registry has a Submit MCP server flow after sign-in; its maintainers review submissions. The official MCP Registry uses its own authenticated publisher. Neither requires maintaining a Hub fork.

In MCPHub, open **Market → Registry (Official)**. Search the exact server name, choose a reviewed version, and inspect its repository and package before installation.

| Integration | Registry name (verified 2026-12-08) | Recommended deployment |
| --- | --- | --- |
| GitHub | `io.github.github/github-mcp-server` | Hosted official Streamable HTTP, personal OAuth; see native template below |
| Overleaf | `io.github.mhmdaskari/overleaf-web-mcp` | Upstream npm v1.5.0 for single-user/local use; separate per-user adapter for shared instances |
| Google Workspace | `io.github.taylorwilsdon/workspace-mcp` | Independent native OAuth service for shared use; registry lists stdio v2.7.1, PyPI also has v2.9.0 |

The registry listing is not a security certification or proof of a working provider account. See the [official MCP Registry](https://registry.modelcontextprotocol.io/) and upstream package documentation.

## 2. Install GitHub with the existing UI (no Python, no fork)

Download [github-personal.json](../templates/github-personal.json) and open **Groups → Import template** in MCPHub. Select the file or paste its JSON. Import creates a new disabled, private server named `github-personal`; it does not overwrite existing servers. Configure the provider's personal OAuth in Servers, verify the client and authorized callback, then enable and consent as the actual user. Test tools/list and a read-only call before any write. The full official remote endpoint is `https://api.githubcopilot.com/mcp/x/all`; all available tools are still limited by OAuth scopes, GitHub policy and client approvals. Existing working connections need not be recreated.

Alternatively, use the Registry's GitHub remote entry; review the URL, remove any static Authorization placeholder if using OAuth, and explicitly configure personal OAuth. Do not use shared PATs. The template is not an OAuth credential and does not pre-authorize access.

## 3. Overleaf

The upstream npm listing already exists. On a single-user local workstation, install with the published `npx --yes overleaf-web-mcp@1.5.0 serve` command and use upstream login instructions. In the 1.3.8 Registry form, inspect generated arguments: a positional `serve` in the Registry is not correctly handled by the current generic argument builder. Replace the generated args with three separate entries: `--yes`, `overleaf-web-mcp@1.5.0`, `serve`. The user must have stdio installation permission. Do not run a global session on a multi-user Hub or assume the headless Hub can open a user's browser.

For a shared Hub, use the existing [Overleaf adapter](https://github.com/Estcool9/overleaf-mcp-quickstart) only after its portable bridge and two-real-user acceptance tests pass. Prefer a separately deployed HTTP MCP adapter when available; the current reference bridge uses the Hub's native per-user credential bindings and a stdio launcher. This adapter is not yet a standalone authenticated remote MCP implementation. No second Overleaf tools fork and no private instance URL are needed. Do not give MCPHub a host Docker socket just to launch a package.

## 4. Google Workspace

The registry entry is for stdio; a shared headless installation requires its own compatible authentication, storage and callback. Use the existing [native OAuth Docker recipe](../integrations/google-workspace/README.md) with a Google Cloud OAuth client, HTTPS and persistent credentials. Add the configured Streamable HTTP URL in **Servers → Add**, set personal OAuth only after validating the upstream resource audience, callback and two independent identities. Local package use may follow the upstream [Workspace docs](https://workspacemcp.com/). Do not advertise custom multi-account extensions as standard upstream behavior.

## 5. Publish new community MCPs

If an upstream server is already registered, improve its metadata or compatibility upstream instead of duplicating its entry. For a genuinely distinct reusable adapter, publish its own audited, versioned package (npm/PyPI or OCI) and a credential-free `server.json`. Use the official [MCP Registry publishing guide](https://modelcontextprotocol.io/registry/quickstart) and the publisher's authenticated namespace. A self-hosted HTTP service should be documented as a deployment recipe; do not register an operator's private hostname as a public remote service. Registry publication requires namespace/package ownership and an actual published artifact. No publication is claimed by this document.

## Verified native import

Catalogue revision 6757eb9f79c8b30d72f4ff7536f166fe76a3cdb0: 14/14 offline tests succeeded, then a disposable official `samanhappy/mcphub:1.3.8` container with no network or production mounts accepted the native template, preserved its private/disabled personal OAuth configuration, refused the duplicate, and retained settings after restart. The container was removed. Actual OAuth consent and tool calls through this newly imported entry are not part of this test.

## 6. Maintenance

Use the official image after backup and verified migration. Keep the existing fork PR for core reliability/atomic-persistence regression fixes and propose them upstream separately. Only deploy a custom image if a reproduced issue cannot be solved through supported settings and the official version fails acceptance; retire the custom image once upstream releases pass the same checks. Keep separate containers only for actual service lifecycles, not for each marketplace listing. Watchtower updates long-running registry images; npm/PyPI packages require explicit version updates, and hosted remote services are managed by their provider. Do not switch a working installation until custom OAuth/Overleaf compatibility and rollback have been verified.

For the target browser-only onboarding experience, see [One URL per connector](one-url.md). Marketplace installation does not replace provider OAuth or a verified multi-user runtime.
