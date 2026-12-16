"""Safe small-angle, exact AGM elliptic, and symplectic Velocity Verlet pendulum solvers."""
from __future__ import annotations
import math

G_STANDARD = 9.80665


def pendulum_period_small_angle(length_m: float, g: float = G_STANDARD) -> float:
    """Small-angle harmonic period T_0 = 2*pi*sqrt(L/g) [s]."""
    if not (math.isfinite(length_m) and math.isfinite(g)) or length_m <= 0.0 or g <= 0.0:
        raise ValueError("Require finite L > 0 and g > 0.")
    return _finite_result(2.0 * math.pi * (math.sqrt(length_m) / math.sqrt(g)))


def pendulum_period_exact_agm(
    length_m: float, theta0_rad: float, g: float = G_STANDARD, tol: float = 1e-15
) -> float:
    """Exact nonlinear period via Gauss's AGM: T(theta0) = T_0 / AGM(1, cos(theta0/2))."""
    if not all(math.isfinite(val) for val in (length_m, theta0_rad, g, tol)):
        raise ValueError("All parameters must be finite real numbers.")
    if length_m <= 0.0 or g <= 0.0 or not (0.0 < tol <= 1e-12):
        raise ValueError("Require L > 0, g > 0, and 0 < tol <= 1e-12.")
    theta0 = abs(theta0_rad)
    if theta0 >= math.pi:
        raise ValueError("Amplitude must satisfy |theta0| < pi rad (period diverges at pi).")
    a, b = 1.0, math.cos(0.5 * theta0)
    for _ in range(50):
        a_next = 0.5 * (a + b)
        b_next = math.sqrt(a * b)
        if abs(a_next - b_next) <= tol * a_next:
             a = a_next
             break
        a, b = a_next, b_next
    else:
        raise ValueError("AGM did not converge within 50 iterations.")
    return _finite_result(pendulum_period_small_angle(length_m, g) / a)


def simulate_verlet_energy_drift(
    length_m: float, theta0_rad: float, dt: float = 1e-3,
    n_steps: int = 21532, g: float = G_STANDARD,
) -> dict[str, float]:
    """Bounded symplectic Velocity Verlet integrator returning max and final relative energy drift."""
    if not all(math.isfinite(v) for v in (length_m, theta0_rad, dt, g)):
        raise ValueError("Inputs must be finite.")
    if length_m <= 0.0 or g <= 0.0 or dt <= 0.0 or type(n_steps) is not int or not (1 <= n_steps <= 100_000):
        raise ValueError("Require L > 0, g > 0, dt > 0, and 1 <= n_steps <= 100000.")
    if not (0.0 < abs(theta0_rad) < math.pi):
        raise ValueError("Require 0 < |theta0_rad| < pi for nonzero initial energy.")
    th, om = theta0_rad, 0.0
    omega_sq = _finite_result(g / length_m)
    if omega_sq <= 0.0 or dt * math.sqrt(omega_sq) > 0.1:
        raise ValueError("Require dimensionless step dt*sqrt(g/L) <= 0.1.")
    # Dimensionless energy per gL avoids cancellation near equilibrium.
    e0 = 2.0 * math.sin(th / 2.0)**2
    if e0 == 0.0:
        raise ValueError("Initial energy is not representable.")
    max_rel, rel = 0.0, 0.0
    a_cur = -omega_sq * math.sin(th)
    for _ in range(n_steps):
        th = th + om * dt + 0.5 * a_cur * dt * dt
        a_new = -omega_sq * math.sin(th)
        om = om + 0.5 * (a_cur + a_new) * dt
        a_cur = a_new
        e_cur = 0.5 * (om / math.sqrt(omega_sq))**2 + 2.0 * math.sin(th / 2.0)**2
        rel = _finite_result(abs(e_cur - e0) / e0)
        if rel > max_rel:
            max_rel = rel
    return {"max_rel_dE": max_rel, "final_rel_dE": rel}


def _finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ValueError("Result is outside the finite binary64 range.")
    return value
