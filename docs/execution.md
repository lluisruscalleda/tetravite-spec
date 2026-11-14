# Execution and composition (proposed protocol)

1. Orchestrator discovers and parses `tetravite.yaml`.
2. It validates the manifest and resolves input/output schemas within the package.
3. It validates an input JSON object against the input schema.
4. It checks policy and runs the command in an isolated environment with enforced resource limits.
5. It sends one JSON document to stdin; a successful command writes one JSON document to stdout and exits 0.
6. It validates the output against the output schema, stores provenance and routes the result to the caller or a subsequent capability.

**Failure contract:** nonzero exit indicates operational failure; diagnostic text belongs on stderr. The orchestrator MUST NOT treat malformed output as success. Retry and cancellation semantics are intentionally unspecified in this alpha proposal.

**Composition:** downstream components consume validated JSON, not undocumented stdout text. `spec.tetra.composition.orchestration: external` means the package has no embedded workflow engine.

**Important:** this is a *proposed* interaction contract. The validator included here does not execute the above workflow.
