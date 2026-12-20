"""Aerodynamics of the delta (ogee) wing (week 4).

Parameters come from data/aero_estimates.csv. They are ESTIMATES: keep
them in that file, not hard-coded here, and cite the paper you used.
Read POLHAMUS_1966 (vortex lift) and POLHAMUS_1968 (drag due to lift).
"""

def lift_coefficient(alpha_rad: float, params: dict) -> float:
    """CL(alpha) with potential + vortex lift. TODO (day 24)."""
    raise NotImplementedError


def drag_coefficient(alpha_rad: float, gear_down: bool, params: dict) -> float:
    """CD including zero-lift drag, lift-induced drag and gear drag.
    TODO (days 25-26)."""
    raise NotImplementedError


def dynamic_pressure(rho: float, V: float) -> float:
    """q [Pa]. TODO (day 22)."""
    raise NotImplementedError
