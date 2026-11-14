# Compatibility notes

This proposal intentionally accepts the fields and values in the existing `seo-technical-auditor-1.0.0` demonstration manifest, including `spec.python`, `spec.security.note`, and `spec.tetra.*`.

The example manifest here is a **reference copy**; the SEO auditor executable is not bundled with `tetravite-spec`. This repository defines a proposed format, not a working SEO service. A validator pass is not evidence that a referenced command is installed or executable.

The alpha API version is experimental and may change before a stable v1. Implementers should pin the manifest schema version and test compatibility before upgrading.
