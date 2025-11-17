from __future__ import annotations
import numpy as np
import numpy.typing as npt


class Footprint:
    def shotnoise(self, ndata: int):
        raise NotImplementedError


class PeriodicBoxFootprint(Footprint):
    def __init__(self, boxsize: npt.ArrayLike):
        self.boxsize = np.full(3, boxsize, dtype=np.float64)

    def volume(self):
        return np.prod(self.boxsize)

    def shotnoise(self, ndata: int):
        return self.volume() / ndata

    def __repr__(self) -> str:
        return f"{type(self).__name__}(boxsize={self.boxsize})"
