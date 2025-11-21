import pytest
from pytest import approx

from coven.footprint import Footprint
from coven.tracer import GalaxyDensity


class MockFootprint(Footprint):
    def shotnoise(self, ndata: int):
        return 1e3**3 / ndata


def test_galaxy_density_init():
    footprint = MockFootprint()
    ndata = 1000
    tracer = GalaxyDensity(name="LRG", index="L", footprint=footprint, ndata=ndata)

    assert tracer.name == "LRG"
    assert tracer.index == "L"
    assert tracer.ndata == ndata
    assert tracer.shotnoise == approx(footprint.shotnoise(ndata))
    assert tracer.nd == approx(1 / tracer.shotnoise)

    with pytest.raises(ValueError):
        GalaxyDensity(name="ELG", index="EL", footprint=footprint)
