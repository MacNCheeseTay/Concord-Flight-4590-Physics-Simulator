"""Atmosphere (week 3). Source: USSA_1976 in data/sources.md.

Only the troposphere (0 to 11 km) is needed for this project.
"""

def temperature(h_m: float, delta_T: float = 0.0) -> float:
    """Air temperature [K] at geopotential altitude h_m.

    delta_T: offset from ISA for the day (19 degC at Paris CDG, see
    data/af4590_conditions.csv).
    TODO (day 16)
    """
    raise NotImplementedError


def pressure(h_m: float) -> float:
    """Static pressure [Pa]. TODO (day 16). Think about QNH 1008 hPa on day 18."""
    raise NotImplementedError


def density(h_m: float, delta_T: float = 0.0) -> float:
    """Air density [kg/m^3] from the ideal gas law. TODO (day 17)."""
    raise NotImplementedError


def speed_of_sound(h_m: float, delta_T: float = 0.0) -> float:
    """[m/s]. TODO (day 17)."""
    raise NotImplementedError


def wind_along_runway(wind_dir_deg: float, wind_kt: float, runway_heading_deg: float) -> float:
    """Headwind (+) / tailwind (-) component [kt]. TODO (day 19).
    Check: 090/04 on runway 26R should come out as a tailwind."""
    raise NotImplementedError
