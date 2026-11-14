"""Static validation of proposed TETRAVITE manifests (does not execute packages)."""
import argparse
import json
from pathlib import Path
import sys

import yaml
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parents[2] / "schemas" / "tetravite-manifest.schema.json"


def validate_manifest(manifest_path: Path, schema_path: Path = SCHEMA) -> list[str]:
    errors = []
    manifest_path = manifest_path.resolve()
    root = manifest_path.parent
    try:
        document = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError, json.JSONDecodeError) as exc:
        return [f"Cannot load manifest or schema: {exc}"]
    for error in Draft202012Validator(schema).iter_errors(document):
        location = "/".join(map(str, error.absolute_path)) or "root"
        errors.append(f"{location}: {error.message}")
    if errors or not isinstance(document, dict):
        return sorted(errors)
    spec = document["spec"]
    contract = spec["tetra"]["contract"]
    if contract["inputSchema"] != spec["inputSchema"] or contract["outputSchema"] != spec["outputSchema"]:
        errors.append("spec.tetra.contract schema paths must match spec schema paths")
    if spec["tetra"]["execution"]["command"] != spec["command"]:
        errors.append("spec.tetra.execution.command must match spec.command")
    if spec["tetra"]["execution"]["runtime"] != spec["runtime"]:
        errors.append("spec.tetra.execution.runtime must match spec.runtime")
    for key in ("inputSchema", "outputSchema"):
        value = spec[key]
        target = (root / value).resolve()
        if Path(value).is_absolute() or not target.is_relative_to(root):
            errors.append(f"{key}: path must stay within package root")
            continue
        if not target.is_file():
            errors.append(f"{key}: referenced file not found: {value}")
            continue
        try:
            content = json.loads(target.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(content)
        except (OSError, UnicodeError, ValueError, Exception) as exc:
            errors.append(f"{key}: invalid JSON Schema: {exc}")
    return sorted(errors)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a proposed TETRAVITE manifest")
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    errors = validate_manifest(args.manifest)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"VALID: {args.manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
