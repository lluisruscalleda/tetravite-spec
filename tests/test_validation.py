import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from tetravite_spec.validate import validate_manifest

EXAMPLE = ROOT / "examples" / "seo-technical-auditor" / "tetravite.yaml"


class ManifestTests(unittest.TestCase):
    def test_reference_manifest(self):
        self.assertEqual(validate_manifest(EXAMPLE), [])

    def test_missing_file(self):
        self.assertTrue(validate_manifest(ROOT / "missing.yaml"))

    def test_rejects_path_escape(self):
        import yaml
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            data = yaml.safe_load(EXAMPLE.read_text())
            data["spec"]["inputSchema"] = "../outside.json"
            data["spec"]["tetra"]["contract"]["inputSchema"] = "../outside.json"
            (directory / "tetravite.yaml").write_text(yaml.safe_dump(data))
            self.assertTrue(any("package root" in e for e in validate_manifest(directory / "tetravite.yaml")))

    def test_rejects_mismatched_contract(self):
        import yaml
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            data = yaml.safe_load(EXAMPLE.read_text())
            data["spec"]["tetra"]["execution"]["command"] = "other"
            (directory / "tetravite.yaml").write_text(yaml.safe_dump(data))
            self.assertTrue(any("must match" in e for e in validate_manifest(directory / "tetravite.yaml")))

    def test_rejects_invalid_version(self):
        import yaml
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            data = yaml.safe_load(EXAMPLE.read_text())
            data["metadata"]["version"] = "banana"
            (directory / "tetravite.yaml").write_text(yaml.safe_dump(data))
            self.assertTrue(any("version" in e for e in validate_manifest(directory / "tetravite.yaml")))


if __name__ == "__main__":
    unittest.main()
