"""Time-stepping (weeks 1-2).

Euler is given in examples/day01_falling_euler.py as the starter.
RK4 is yours.
"""
from typing import Callable

import numpy as np

Deriv = Callable[[float, np.ndarray], np.ndarray]


def euler_step(f: Deriv, t: float, y: np.ndarray, dt: float) -> np.ndarray:
    """One explicit Euler step: y_next = y + dt * f(t, y). (Given.)"""
    return y + dt * f(t, y)


def rk4_step(f: Deriv, t: float, y: np.ndarray, dt: float) -> np.ndarray:
    """One classical 4th-order Runge-Kutta step. TODO (day 9).
    Check (day 10): on dy/dt = -y, halving dt cuts the error about 16x."""
    raise NotImplementedError
