"""Checks for later weeks. Remove the skip mark on the day you build each piece."""
import pytest


@pytest.mark.skip(reason="remove on day 10")
def test_rk4_exponential_decay():
    # TODO: rk4_step on dy/dt = -y from y=1 for 1 s; compare with exp(-1).
    ...


@pytest.mark.skip(reason="remove on day 17")
def test_isa_sea_level():
    # TODO: temperature(0)=288.15 K, pressure(0)=101325 Pa, density(0)~1.225 kg/m^3
    ...


@pytest.mark.skip(reason="remove on day 16")
def test_isa_tropopause():
    # TODO: temperature(11000)=216.65 K, pressure(11000)~22632 Pa
    ...


@pytest.mark.skip(reason="remove on day 19")
def test_tailwind_on_26R():
    # TODO: wind 090/04 on runway heading ~260 gives a tailwind of about 4 kt
    ...
