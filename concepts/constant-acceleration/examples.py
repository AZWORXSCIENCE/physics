"""Safe constant-acceleration 1D and 2D kinematics for physics.mechanics.constant-acceleration."""
from __future__ import annotations
import math
from fractions import Fraction

G_STANDARD = 9.80665 # m/s^2 conventional standard gravity (3rd CGPM, 1901)


def const_accel_state(x0: float, v0: float, a: float, t: float) -> tuple[float, float]:
    """Return (position x [m], velocity v [m/s]) at elapsed time t [s]."""
    if not all(math.isfinite(val) for val in (x0, v0, a, t)):
         raise ValueError("All kinematic inputs must be finite real numbers.")
    v = v0 + a * t
    x = x0 + v0 * t + 0.5 * a * t * t
    return _finite_result(x), _finite_result(v)


def stopping_distance(v0: float, a: float) -> float:
    """Compute signed stopping displacement Delta x = -v0^2 / (2a) when deceleration opposes v0."""
    if not (math.isfinite(v0) and math.isfinite(a)):
         raise ValueError("Inputs must be finite real numbers.")
    if v0 == 0.0:
         return 0.0
    if a == 0.0 or (v0 > 0) == (a > 0):
         raise ValueError("Acceleration must be nonzero and opposite in sign to v0 to stop.")
    try:
        return _finite_result(float(-Fraction(v0)**2 / (2 * Fraction(a))))
    except OverflowError as exc:
        raise ValueError("Stopping displacement is outside binary64 range.") from exc


def _finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ValueError("Result is outside the finite binary64 range.")
    return value
