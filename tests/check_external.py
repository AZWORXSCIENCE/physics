"""Verify external prerequisite records against the pinned merged Mathematics revision."""
from pathlib import Path
import hashlib
import json
import sys

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "CONCEPT_DEPENDENCIES.json").read_text())
math_root = Path(sys.argv[1])
for dep in catalog["external_dependencies"]:
    raw = (math_root / dep["path"]).read_bytes()
    obj = json.loads(raw)
    sha = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if (obj["id"], obj["version"], sha) != (dep["id"], dep["version"], dep["blob_sha"]):
        raise SystemExit(f"Dependency mismatch: {dep['id']}")
    print(f"{dep['id']}: PASS (ID/version/blob)")
