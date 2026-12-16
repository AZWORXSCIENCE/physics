"""Safe Newtonian dynamics models for physics.mechanics.newtons-se cond-law."""
from __future__ import annotations
import math
from typing import Any

G_STANDARD = 9.80665


def acceleration_2d(fx: float, fy: float, mass: float) -> tuple[float, float]:
    """Compute 2D acceleration a = F / m for finite forces and strictly positive mass."""
    if not all(math.isfinite(val) for val in (fx, fy, mass)):
         raise ValueError("Forces and mass must be finite real numbers.")
    if mass <= 0.0:
         raise ValueError("Inertial mass must be strictly positive (m > 0).")
    return (_finite_result(fx / mass), _finite_result(fy / mass))


def inclined_plane_dynamics(
    mass: float, theta_rad: float, mu_s: float, mu_k: float, g: float  = G_STANDARD
) -> dict[str, Any]:
    """Solve static equilibrium vs. downslope sliding on a rough incline."""
    vals = (mass, theta_rad, mu_s, mu_k, g)
    if not all(math.isfinite(val) for val in vals):
        raise ValueError("All parameters must be finite.")
    if mass <= 0.0 or g < 0.0 or mu_s < 0.0 or mu_k < 0.0 or mu_k > mu_s or not (0.0 <= theta_rad <= math.pi / 2.0):
        raise ValueError("Require m > 0, g >= 0, mu_s >= 0, 0 <= mu_k <= mu_s, and 0 <= theta <= pi/2.")
    weight = _finite_result(mass * g)
    sin_theta = math.sin(theta_rad)
    cos_theta = 0.0 if theta_rad == math.pi / 2 else math.cos(theta_rad)
    normal = weight * cos_theta
    f_parallel = weight * sin_theta
    if g == 0.0 or sin_theta <= mu_s * cos_theta:
        return {"state": "static_equilibrium", "a": 0.0, "normal": normal, "friction": f_parallel}
    f_k = mu_k * normal
    return {"state": "sliding_down", "a": _finite_result(g * (sin_theta - mu_k * cos_theta)), "normal": normal, "friction": f_k}


def atwood_machine(m1: float, m2: float, g: float = G_STANDARD) -> tuple[float, float]:
    """Return (acceleration a [m/s^2] positive toward m2, string tension T [N])."""
    if not all(math.isfinite(val) for val in (m1, m2, g)) or m1 <= 0.0 or m2 <= 0.0 or g < 0.0:
        raise ValueError("Require finite m1 > 0, m2 > 0, and g >= 0.")
    scale = max(m1, m2)
    u, v = m1 / scale, m2 / scale
    a = ((v - u) / (u + v)) * g
    tension = (min(m1, m2) * (2.0 / (u + v))) * g
    return _finite_result(a), _finite_result(tension)


def _finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ValueError("Result is outside the finite binary64 range.")
    return value
