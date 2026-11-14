# TETRAVITE Specification

![Status](https://img.shields.io/badge/status-proposal-orange) ![Spec](https://img.shields.io/badge/spec-v0.1.0-blue) ![API](https://img.shields.io/badge/api-v1alpha1-blue)

**Four pillars. One intelligent component.** An open, proposed packaging and interoperability contract for orchestrated capabilities. This repository defines a **Tetravite** package and provides a working manifest validator. It is **not** a hosted service, an AI model, or an orchestrator implementation.

## Why TETRA?

The Greek prefix **tetra-** means **four**. A Tetravite has four architectural pillars:

| Pillar | Question | Requirements |
| --- | --- | --- |
| **Contract** | What does it do? | Manifest, JSON input and output schemas, capability declarations |
| **Execution** | How does it run? | Runtime, entrypoint, invocation convention, resource limits |
| **Trust** | How is it checked? | Schema validation, tests, security policy, failure semantics |
| **Composition** | How does it connect? | JSON interoperability, orchestration metadata, routing compatibility |

These are **engineering principles**, not four separate AI models.

## What is a Tetravite?

A **Tetravite** is a versioned, portable, contract-driven **capability unit** packaged for discovery, validation, execution and composition by an external orchestrator. It may perform ordinary computation, call an API, invoke an LLM, or combine those approaches.

**What it is not:** it is not itself a foundation model or model weights; not necessarily an autonomous agent; not a prompt alone; not just an arbitrary ZIP; not a workflow engine or orchestration server; and not a security sandbox. A declared permission is not proof that an execution environment enforces it.

**Why it is not simply an AI model:** a model computes predictions from inputs. A Tetravite declares an *operational interface*: what can be invoked, its input and output contracts, execution requirements, validation, permissions, and how other capabilities can consume its results. A fully deterministic SEO audit tool can therefore be a Tetravite without using AI.

## Interaction with an orchestrator

```mermaid
flowchart TD
    A[User or workflow] --> B[External orchestrator]
    B --> C[Discover tetravite.yaml]
    C --> D[Validate manifest and input JSON]
    D --> E[Authorize and isolate execution]
    E --> F[Run Tetravite capability]
    F --> G[Validate output JSON]
    G --> H[Return result or compose next tool]
```

The orchestrator **MUST** enforce actual permissions, resource limits and isolation; the manifest is only a declaration. This repository does not implement the orchestrator. The proposed CLI convention uses JSON on stdin and stdout; operational errors are reported to stderr with a nonzero exit code. See [execution](docs/execution.md).

## Repository structure

```text
tetravite-spec/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── pyproject.toml
├── requirements.lock
├── schemas/tetravite-manifest.schema.json
├── docs/specification.md
├── docs/execution.md
├── docs/security.md
├── docs/compatibility.md
├── examples/seo-technical-auditor/tetravite.yaml
├── examples/seo-technical-auditor/schemas/input.json
├── examples/seo-technical-auditor/schemas/output.json
├── src/tetravite_spec/__init__.py
├── src/tetravite_spec/validate.py
├── tests/test_validation.py
└── .github/workflows/ci.yml
```

## Quick start

Python 3.11+.

```bash
python -m pip install -e .
tetravite-validate examples/seo-technical-auditor/tetravite.yaml
python -m unittest discover -s tests -v
```

Validation checks manifest shape, known fields, schema references, and the referenced JSON Schemas. It does **not** verify that the declared executable works, that dependencies are safe, or that an orchestrator will accept the package.

## Compatibility

The included example follows the manifest fields used by the earlier `seo-technical-auditor-1.0.0` proof of concept. `v1alpha1` remains experimental. See [compatibility](docs/compatibility.md) for compatibility rules and limitations.

## Versioning and governance

This repository is an **independent proposal** (`spec v0.1.0`); `tetravite.dev/v1alpha1` is an illustrative API identifier, **not** a claim that a domain or standard has been registered. Changes to this proposal are reviewed through pull requests. Breaking changes to the alpha manifest are possible; see [CONTRIBUTING.md](CONTRIBUTING.md).

Licensed under MIT; see [LICENSE](LICENSE).
