# Security policy

This project is pre-release. Report security issues privately using the repository's private vulnerability reporting feature if available, or contact the maintainer privately through their GitHub profile. Do not file public issues with sensitive data or exploit details.

Use HTTPS for remote authentication, scoped personal credentials, encrypted persistent credential storage, least privilege and restricted visibility. Keep OAuth client secrets out of Git and logs; use local protected files or the operator's secret manager. The Google OAuth app is configured by each administrator. Overleaf uses unofficial browser-facing APIs; respect service terms and do not capture passwords. The Overleaf reference bridge requires a compatible instance and approved callback routing.

The planner cannot prove live identity isolation. Test two distinct accounts, revocation and expiry in staging. No silent retries of write operations. Never mount the host Docker socket into a public MCP gateway. Only expose the required HTTPS routes. Do not claim production readiness until the matrix is complete.
