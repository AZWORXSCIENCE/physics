"""Safe mechanical energy accounting utilities for physics.mechanics.energy-conservation."""
from __future__ import annotations
import math

G_STANDARD = 9.80665


def mechanical_energy(
    mass: float, speed: float, height: float,
    k_spring: float = 0.0, dx_spring: float = 0.0, g: float = G_STANDARD,
) -> dict[str, float]:
    """Compute kinetic, gravitational potential, elastic potential, and total mechanical energy [J]."""
    vals = (mass, speed, height, k_spring, dx_spring, g)
    if not all(math.isfinite(val) for val in vals):
        raise ValueError("All energy inputs must be finite real numbers.")
    if mass <= 0.0 or speed < 0.0 or k_spring < 0.0 or g < 0.0:
        raise ValueError("Require m > 0, speed >= 0, k_spring >= 0, and g >= 0.")
    k_en = 0.5 * mass * speed * speed
    u_g = mass * g * height
    u_s = 0.5 * k_spring * dx_spring * dx_spring
    return {"K": _finite_result(k_en), "U_g": _finite_result(u_g), "U_s": _finite_result(u_s), "E_total": _finite_result(k_en + u_g + u_s)}


def final_speed_energy(
    mass: float, v_i: float, h_i: float, h_f: float,
    w_nc: float = 0.0, g: float = G_STANDARD,
) -> float:
    """Solve final speed from Delta K + Delta U_g = W_nc, rejecting classically forbidden states."""
    vals = (mass, v_i, h_i, h_f, w_nc, g)
    if not all(math.isfinite(val) for val in vals) or mass <= 0.0 or g < 0.0 or v_i < 0.0:
        raise ValueError("Require finite inputs with m > 0 and g >= 0.")
    terms = [_finite_result(v_i * v_i), _finite_result(2.0 * g * (h_i - h_f)), _finite_result(2.0 * w_nc / mass)]
    try:
        v_f_sq = _finite_result(math.fsum(terms))
    except OverflowError as exc:
        raise ValueError("Energy balance outside binary64 range.") from exc
    uncertainty = 4 * math.ulp(max(map(abs, terms)))
    if v_f_sq < -uncertainty:
        raise ValueError("Classically forbidden state: insufficient energy (K_f < 0).")
    return 0.0 if abs(v_f_sq) <= uncertainty else math.sqrt(v_f_sq)


def _finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ValueError("Result is outside the finite binary64 range.")
    return value
