# Tetravite manifest specification (proposal v0.1.0)

## Terminology

**MUST**, **SHOULD**, and **MAY** describe normative requirements of this proposal. A Tetravite is a package with a root `tetravite.yaml`, referenced JSON schemas, and an executable capability supplied by the package or its declared runtime.

## Required fields

- `apiVersion`: exact string `tetravite.dev/v1alpha1`.
- `kind`: `Tool` (the only kind standardized in this alpha proposal).
- `metadata.name`: lowercase DNS-like identifier; `metadata.version`: semantic version `MAJOR.MINOR.PATCH`; `metadata.description`: human-readable summary.
- `spec.runtime`: `python` for the initial profile; `spec.entrypoint` and `spec.command`: callable identity and CLI name.
- `spec.inputSchema`, `spec.outputSchema`: relative paths to JSON Schema documents in the package.
- `spec.capabilities`: list of declared capability identifiers.
- `spec.limits`: `timeoutSeconds` and `maxResponseBytes`.
- `spec.security.networkAccess`: `none` or `public-http-only` (declaration, not enforcement).
- `spec.tetra`: all four pillars, with the required fields shown in the schema.

The complete machine-checkable structure is in [`schemas/tetravite-manifest.schema.json`](../schemas/tetravite-manifest.schema.json). Unknown fields are allowed for forward-compatible experimentation but are not guaranteed to be understood by other implementations.

## TETRA pillars

1. **Contract:** `manifest`, `inputSchema`, `outputSchema`, `interface` (`json-stdin-stdout`).
2. **Execution:** `runtime`, `command`, `deterministic`.
3. **Trust:** `testCommand`, `validation`, `isolation`.
4. **Composition:** `role`, `invocation`, `input`, `output`, `orchestration`.

## Package format

A distribution MAY be a `.zip` with a single root directory. Within that directory, `tetravite.yaml` MUST exist and schema paths MUST be relative, must not traverse outside the root, and MUST resolve to files. `pyproject.toml`, `requirements.lock`, `README.md`, `src/` and `tests/` are RECOMMENDED for Python packages; they are not required by the generic manifest schema. Packages MUST NOT assume that validation implies execution authorization.

## Compatibility

A compatible manifest is one that satisfies this alpha schema. A compatible **runtime** must additionally implement input/output schema enforcement, invocation, isolation and limits. This repository only provides manifest validation, not runtime compatibility certification.
