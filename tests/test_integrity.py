"""Check exact Mission 05 physics scope and referential integrity."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
IDS = {'physics.mechanics.constant-acceleration', 'physics.mechanics.newtons-second-law', 'physics.oscillations.simple-pendulum', 'physics.mechanics.uniform-motion', 'physics.mechanics.energy-conservation', 'physics.measurement.si-units'}
REQUIRED = {
    "concept.json", "theory.md", "learn.id.md", "derivation.md", "references.bib",
    "examples.py", "test_cases.json", "evidence.md",
}

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def records():
    return {p.parent.name: read(p) for p in (ROOT / "concepts").glob("*/concept.json")}

def bibkeys(path):
    keys = re.findall(r"(?m)^@\w+\{([^,]+),", path.read_text())
    if len(keys) != len(set(keys)):
        raise AssertionError(f"Duplicate citation key in {path}")
    return set(keys)


class IntegrityTests(unittest.TestCase):
    def test_scope_and_required_files(self):
        docs = records()
        self.assertEqual({o["id"] for o in docs.values()}, IDS)
        self.assertEqual(len(docs), 6)
        for slug, o in docs.items():
            with self.subTest(slug=slug):
                self.assertEqual(o["id"].split(".")[-1], slug)
                self.assertEqual(o["domain"], "physics")
                for name in REQUIRED:
                    self.assertGreater((ROOT / "concepts" / slug / name).stat().st_size, 0)
                # Rights and editorial level stay conservative until founder clearance.
                self.assertEqual(o["validation"]["level"], "L0")
                self.assertEqual(o["license"], "NOASSERTION")

    def test_dependencies_are_resolved_and_acyclic(self):
        docs = {o["id"]: o for o in records().values()}
        pending = set(docs)
        catalog = read(ROOT / "CONCEPT_DEPENDENCIES.json")
        external = {n["id"]: n for n in catalog["external_dependencies"]}
        needed = {dep for o in docs.values() for dep in o["prerequisites"] if dep not in docs}
        self.assertEqual(set(external), needed)
        for dep in external.values():
            self.assertEqual(dep["repository"], "AZWORXSCIENCE/mathematics")
            self.assertEqual(dep["revision"], "0307a587a34ceb0c84aeb8eee2a0c5c8a19605be")
            self.assertEqual(dep["version"], "0.1.0")
            self.assertRegex(dep["blob_sha"], r"^[0-9a-f]{40}$")
        finished = set(external)
        while pending:
            ready = {k for k in pending if set(docs[k]["prerequisites"]) <= finished}
            self.assertTrue(ready, f"Unresolved or cyclic prerequisites: {pending}")
            finished |= ready
            pending -= ready
        catalog = read(ROOT / "CONCEPT_DEPENDENCIES.json")
        self.assertEqual({n["id"] for n in catalog["nodes"]}, IDS)
        for n in catalog["nodes"]:
            self.assertEqual(n["prerequisites"], docs[n["id"]]["prerequisites"])
            self.assertEqual(n["version"], docs[n["id"]]["version"])
            self.assertEqual(read(ROOT / n["path"])["id"], n["id"])

    def test_reference_integrity(self):
        sources = read(ROOT / "SOURCE_REGISTRY.json")["sources"]
        keys = [s["key"] for s in sources]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(set(keys), bibkeys(ROOT / "REFERENCES.bib"))
        used = set()
        for slug, o in records().items():
            refs = set(o["references"])
            self.assertTrue(refs <= set(keys))
            self.assertEqual(refs, bibkeys(ROOT / "concepts" / slug / "references.bib"))
            used |= refs
        self.assertEqual(used, set(keys))

    def test_translation_version_evidence_and_manifest(self):
        for slug, o in records().items():
            path = ROOT / "concepts" / slug
            with self.subTest(slug=slug):
                self.assertIn(o["version"], (path / "learn.id.md").read_text())
                self.assertIn(o["id"], (path / "learn.id.md").read_text())
                self.assertTrue(all((path / x).is_file() for x in o["evidence"]))
                manifest = read(path / "test_cases.json")
                self.assertEqual(manifest["concept_id"], o["id"])
                names = [c["name"] for c in manifest["cases"]]
                self.assertEqual(len(names), len(set(names)))
                self.assertTrue({"normal", "boundary", "invalid"} <= {c["category"] for c in manifest["cases"]})

    def test_no_export_markup(self):
        for p in (ROOT / "concepts").rglob("*"):
            if p.suffix in {".json", ".py", ".md", ".bib"}:
                text = p.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"\[span_\d+\]|googleusercontent\.com/visual_element|\u200b", str(p))
