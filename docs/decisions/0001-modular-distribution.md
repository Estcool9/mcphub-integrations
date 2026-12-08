# ADR 0001: modular distribution

Accepted as the initial design. Keep the hub upstream-compatible and use independent services for complex connectors. An external catalogue and safe installer are preferred over bundling every dependency or granting the hub Docker administrator access. Fork the core only for generic, tested fixes; contribute them upstream. Consequence: setup remains partly manual until auth-specific integration tests and an installer UI exist.
