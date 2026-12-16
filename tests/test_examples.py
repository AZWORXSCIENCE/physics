"""Execute declarative concept cases; never evaluate arbitrary expressions."""
from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def module(path):
    spec = importlib.util.spec_from_file_location(path.parent.name.replace("-", "_"), path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

def cases():
    for path in sorted((ROOT / "concepts").glob("*/test_cases.json")):
        manifest = read(path)
        code = module(path.parent / "examples.py")
        for case in manifest["cases"]:
            yield manifest["concept_id"], code, manifest["tolerance_policy"], case

def compare(actual, expected, rel_tol, abs_tol):
    if isinstance(expected, bool):
        return actual is expected
    if isinstance(expected, dict):
        # Some research fixtures specify a subset of the result fields.
        return isinstance(actual, dict) and all(
            k in actual and compare(actual[k], v, rel_tol, abs_tol)
            for k, v in expected.items()
        )
    if isinstance(expected, list):
        return isinstance(actual, (list, tuple)) and len(actual) == len(expected) and all(
            compare(a, b, rel_tol, abs_tol) for a, b in zip(actual, expected)
        )
    if isinstance(expected, (int, float)):
        return isinstance(actual, (int, float)) and not isinstance(actual, bool) and (
            math.isfinite(actual) and math.isclose(actual, expected, rel_tol=rel_tol, abs_tol=abs_tol)
        )
    return actual == expected

def execute(cid, code, policy, case):
    rel = case.get("override_rel_tol", policy.get("rel_tol", policy.get("analytic_agm_rel_tol", 1e-12)))
    abs_ = case.get("override_abs_tol", policy.get("abs_tol", 1e-15))
    expected_exception = case.get("expected_exception")
    expected = case.get("expected", case.get("expected_one_sided"))
    try:
        if "check" in case:
            assert case["check"] == "dim(kg) * dim(m/s^2) == dim(N)"
            units = code.ISQ_UNITS
            actual = code.dim_mul(units["kg"], code.dim_mul(units["m"], code.dim_pow(units["s"], -2)))
            return {"concept_id": cid, "name": case["name"], "origin": case.get("origin", "research"),
                    "case": case, "observed": actual, "status": "PASS" if actual == tuple(expected) else "FAIL"}
        function = case["function"]
        args = {
            k: float(v) if isinstance(v, str) and v in ("NaN", "Infinity", "-Infinity") else v
            for k, v in case["inputs"].items()
        }
        if function.startswith("_"):
            raise AssertionError("Private helper is not a test target")
        actual = getattr(code, function)(**args)
        if "expected_max_rel_dE_below" in case:
            passed = (not expected_exception and 0 <= actual["final_rel_dE"] <= actual["max_rel_dE"]
                      < case["expected_max_rel_dE_below"])
        else:
            passed = not expected_exception and compare(actual, expected, rel, abs_)
    except Exception as exc:
        actual = {"exception": type(exc).__name__, "message": str(exc)}
        passed = expected_exception == type(exc).__name__
    return {
        "concept_id": cid, "name": case["name"], "origin": case.get("origin", "research"),
        "case": case, "expected": {"exception": expected_exception} if expected_exception else expected,
        "observed": actual, "relative_tolerance": rel, "absolute_tolerance": abs_,
        "status": "PASS" if passed else "FAIL",
    }

def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for cid, code, policy, case in cases():
        def check(cid=cid, code=code, policy=policy, case=case):
            result = execute(cid, code, policy, case)
            if result["status"] != "PASS":
                raise AssertionError(json.dumps(result, ensure_ascii=False))
        suite.addTest(unittest.FunctionTestCase(check, description=f"{cid}: {case['name']}"))
    return suite
