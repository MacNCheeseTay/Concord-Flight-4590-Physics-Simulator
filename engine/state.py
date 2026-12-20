"""Aircraft state (week 2).

The state vector your integrator steps forward. Suggested fields:
    x      along-runway / ground distance [m]
    h      altitude above runway [m]
    V      true airspeed [m/s]
    gamma  flight path angle [rad]
    theta  pitch attitude [rad]
    m      mass [kg]
"""
from dataclasses import dataclass

import numpy as np


@dataclass
class State:
    # TODO (day 11): add the fields above with units in comments.
    pass

    def to_array(self) -> np.ndarray:
        """TODO (day 11): pack fields into a 1D NumPy array (fixed order)."""
        raise NotImplementedError

    @classmethod
    def from_array(cls, arr: np.ndarray) -> "State":
        """TODO (day 11): inverse of to_array. Test: round trip is identical."""
        raise NotImplementedError
