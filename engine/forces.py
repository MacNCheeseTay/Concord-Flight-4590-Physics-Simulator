"""Force sum (week 5-6).

Forces in the flight-path frame: thrust, lift, drag, weight, and on the
ground the normal force and rolling friction. Draw the free-body diagram
on paper first (day 13) and keep it in notebooks/.
"""

def ground_roll_accel(state, env, params) -> float:
    """dV/dt while on the runway [m/s^2]. TODO (days 31-32)."""
    raise NotImplementedError


def airborne_derivatives(state, env, params):
    """Time derivatives of the airborne state (x, h, V, gamma, ...).
    TODO (day 36). This is the heart of the engine; derive it yourself."""
    raise NotImplementedError
