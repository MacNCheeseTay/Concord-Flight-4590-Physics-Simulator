"""Failure events at BEA times (week 8). Source: data/af4590_timeline.csv.

Ideas for the event list:
    tyre burst (175 kt), engine 2 surge (~14:43:12), engine 1 transient
    surge (~14:43:12-13), engine 2 shut down (~14:43:25-29),
    gear fails to retract (requested 14:43:30).
The fire itself is NOT simulated; it is only drawn in plots.
"""

def load_timeline(path: str):
    """Read the timeline CSV into a list of events. TODO (day 50)."""
    raise NotImplementedError


def engine_factors_at(t_s: float, scenario: dict):
    """Per-engine thrust factors at time t for a scenario.
    scenario['fire_out_time'] drives the week-10 sweep. TODO (days 51-52, 65)."""
    raise NotImplementedError
