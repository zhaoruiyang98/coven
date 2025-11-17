import numpy as np
from pytest import approx
from coven.footprint import PeriodicBoxFootprint


def test_periodicboxfootprint_init():
    boxsize = 2500.0
    footprint = PeriodicBoxFootprint(boxsize)
    assert (footprint.boxsize == [boxsize, boxsize, boxsize]).all()

    boxsize = [2500.0, 3000.0, 3500.0]
    footprint = PeriodicBoxFootprint(boxsize)
    assert (footprint.boxsize == boxsize).all()


def test_periodicboxfootprint_volume():
    boxsize = [2500.0, 3000.0, 3500.0]
    footprint = PeriodicBoxFootprint(boxsize)
    assert footprint.volume() == approx(np.prod(boxsize))


def test_periodicboxfootprint_shotnoise():
    footprint = PeriodicBoxFootprint([2500.0, 3000.0, 3500.0])
    ndata = 1000000
    expected_shotnoise = 1 / (ndata / footprint.volume())
    assert footprint.shotnoise(ndata) == approx(expected_shotnoise)
