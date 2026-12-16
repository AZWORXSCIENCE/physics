"""Exact SI constants, 24 prefixes, and ISQ dimensional algebra for physics.measurement.si-units."""
from __future__ import annotations
import math

SI_DEFINING_CONSTANTS = {
    "dv_Cs_Hz": 9_192_631_770.0,
    "c_m_per_s": 299_792_458.0,
    "h_J_s": 6.62607015e-34,
    "e_C": 1.602176634e-19,
    "k_J_per_K": 1.380649e-23,
    "N_A_per_mol": 6.02214076e23,
    "K_cd_lm_per_W": 683.0,
}

SI_PREFIX_EXPONENTS: dict[str, int] = {
    "Q": 30, "R": 27, "Y": 24, "Z": 21, "E": 18, "P": 15, "T": 12, "G": 9,
    "M": 6, "k": 3, "h": 2, "da": 1, "": 0,
    "d": -1, "c": -2, "m": -3, "µ": -6, "u": -6, "n": -9, "p": -12, "f": -15,
    "a": -18, "z": -21, "y": -24, "r": -27, "q": -30,
}

# Dimensional exponent tuple: (L, M, T, I, Theta, N, J)
DimVec = tuple[int, int, int, int, int, int, int]
ISQ_UNITS: dict[str, DimVec] = {
    "1": (0, 0, 0, 0, 0, 0, 0), "rad": (0, 0, 0, 0, 0, 0, 0),
    "m": (1, 0, 0, 0, 0, 0, 0), "kg": (0, 1, 0, 0, 0, 0, 0),
    "s": (0, 0, 1, 0, 0, 0, 0),
    "A": (0, 0, 0, 1, 0, 0, 0), "K": (0, 0, 0, 0, 1, 0, 0),
    "mol": (0, 0, 0, 0, 0, 1, 0), "cd": (0, 0, 0, 0, 0, 0, 1), "Hz": (0, 0, -1, 0, 0, 0, 0),
    "N": (1, 1, -2, 0, 0, 0, 0), "Pa": (-1, 1, -2, 0, 0, 0, 0),
    "J": (2, 1, -2, 0, 0, 0, 0), "W": (2, 1, -3, 0, 0, 0, 0),
}


def convert_si_prefix(value: float, from_prefix: str, to_prefix: str) -> float:
    """Convert scalar value between any two of the 24 SI decimal prefixes."""
    if not math.isfinite(value):
        raise ValueError("Value must be a finite real number.")
    if from_prefix not in SI_PREFIX_EXPONENTS or to_prefix not in SI_PREFIX_EXPONENTS:
        raise ValueError("Unknown SI prefix symbol.")
    exp_diff = SI_PREFIX_EXPONENTS[from_prefix] - SI_PREFIX_EXPONENTS[to_prefix]
    return _finite_result(value * (10.0 ** exp_diff))


def _dim(d):
    if len(d) != 7 or any(type(x) is not int for x in d):
        raise ValueError("Dimension must have exactly seven integer exponents.")
    return d

def dim_mul(d1: DimVec, d2: DimVec) -> DimVec:
    _dim(d1); _dim(d2)
    return tuple(a + b for a, b in zip(d1, d2)) # type: ignore[return-value]


def dim_pow(d: DimVec, power: int) -> DimVec:
    _dim(d)
    if isinstance(power, bool) or not isinstance(power, int):
        raise ValueError("Integer exponent required for ISQ dimensional power.")
    return tuple(a * power for a in d) # type: ignore[return-value]


def _finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ValueError("Result is outside the finite binary64 range.")
    return value
