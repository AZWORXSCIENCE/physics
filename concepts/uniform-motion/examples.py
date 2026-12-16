"""Safe 1D and 2D uniform-motion kinematics for physics.mechanics.uniform-motion."""
from __future__ import annotations
import math
from typing import Any


def uniform_position_1d(x0: float, v: float, t: float, t0: float = 0.0) -> float:
    """Evaluate x(t) = x0 + v * (t - t0) in SI units (m, m/s, s)."""
    if not all(math.isfinite(val) for val in (x0, v, t, t0)):
         raise ValueError("All kinematic inputs must be finite real numbers.")
    return _finite_result(x0 + v * (t - t0))


def rendezvous_time_1d(
    x1_0: float, v1: float, x2_0: float, v2: float, tol: float = 1e-12
) -> dict[str, Any]:
    """Solve on the entire real time axis; tol retained for compatibility, not classification."""
    if not all(math.isfinite(val) for val in (x1_0, v1, x2_0, v2, tol)) or tol < 0.0:
         raise ValueError("Inputs must be finite real numbers with tol >= 0.")
    dv = v1 - v2
    dx = x2_0 - x1_0
    if v1 == v2:
         if x1_0 == x2_0:
             return {"status": "always_coincident", "t": 0.0, "x": x1_0}
         return {"status": "never_meet", "t": None, "x": None}
    t_meet = _finite_result(_finite_result(dx) / _finite_result(dv))
    return {"status": "unique_meeting", "t": t_meet, "x": _finite_result(x1_0 + v1 * t_meet)}


def _finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ValueError("Result is outside the finite binary64 range.")
    return value
