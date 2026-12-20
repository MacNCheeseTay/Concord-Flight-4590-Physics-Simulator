"""Engines (week 5). 4 x Olympus 593 Mk610, 169.2 kN each with reheat
(data/concorde_specs.csv). Thrust change with speed is an ESTIMATE."""
import numpy as np


def engine_thrusts(V: float, rho: float, engine_factor: np.ndarray) -> np.ndarray:
    """Thrust of each of the 4 engines [N], shape (4,).

    engine_factor: 0..1 per engine (1 = full reheat, 0 = shut down).
    Failure events (engine/events.py) change engine_factor over time.
    TODO (days 29-30)
    """
    raise NotImplementedError
