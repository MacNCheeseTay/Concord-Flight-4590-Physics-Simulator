"""Run a full takeoff (weeks 6-10).

Loop: read state -> environment -> forces -> derivatives -> rk4_step ->
log -> check events / phase changes (ground roll, rotation, airborne).
"""

def run(scenario: dict, dt: float = 0.05, t_end: float = 120.0):
    """Return a log (dict of NumPy arrays: t, x, h, V, ...). TODO (day 40)."""
    raise NotImplementedError
