# Security model and limitations

The manifest declares intent; the host orchestrator must enforce it. In particular, `networkAccess: public-http-only` is not a firewall and does not prevent DNS rebinding, SSRF or redirect-based access to internal networks.

An orchestrator SHOULD run packages with least privilege, no ambient secrets, bounded CPU/memory/time, constrained filesystem, outbound egress enforcement, pinned dependencies, and tamper-evident artifacts. It MUST validate schema paths and MUST NOT execute arbitrary package code during static manifest validation.

The included validator loads YAML with `yaml.safe_load`, checks that referenced schema paths remain within the manifest directory, and validates JSON Schema structure. It does not analyze package code, prove supply-chain integrity, or guarantee that execution is safe.

For untrusted submissions, use a separate hardened sandbox and security review before execution.
