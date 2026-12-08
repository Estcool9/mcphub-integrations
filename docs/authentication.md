# Authentication and identity

- MCPHub downstream client auth is distinct from upstream connector auth and from dashboard management API auth.
- GitHub: configure personal upstream OAuth (`oauth.identityMode: personal` per v1.3.8), use operator-provided registered client or supported dynamic registration, verify scopes and resource audience. Never use a shared account as a substitute for personal grants.
- Google: use native upstream OAuth 2.1, a dedicated HTTPS issuer/resource URL and an administrator-owned Google Cloud project. Review Google verification requirements, consent and enabled APIs. Keep separate accounts separate; do not synthesize identities from model arguments. For hub routing use an explicit supported per-user broker/credential design, not global header forwarding.
- Overleaf: the reference adapter stores one encrypted binding per authenticated hub user and starts a distinct runtime. It is not generic OAuth or a universal Overleaf.com callback. Use only a deployment compatible with its documented callback requirements.
- Confirm anonymous denial, two users with distinct accounts and no cross-access, logout/revoke, refresh after expiry, concurrency and write restrictions. Record results with synthetic identifiers only.

References: [MCPHub OAuth v1.3.8](https://github.com/samanhappy/mcphub/blob/v1.3.8/docs/features/oauth.mdx), [Workspace deployment](https://workspacemcp.com/docs/deployment), [Overleaf adapter](https://github.com/Estcool9/overleaf-mcp-quickstart).
