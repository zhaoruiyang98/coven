from __future__ import annotations
from typing import Any

from coven.footprint import Footprint


class GalaxyDensity:
    def __init__(
        self, name: str, index: str, footprint: Footprint, ndata: int | None = None, shotnoise: float | None = None
    ):
        self.name = name
        if len(index) != 1:
            raise ValueError("index must be a single character string")
        self.index = index
        self.footprint = footprint
        self.ndata = ndata

        self.shotnoise = shotnoise if self.ndata is None else self.footprint.shotnoise(self.ndata)
        self.nd = None if self.shotnoise is None else 1 / self.shotnoise

    @property
    def shotnoise(self) -> Any:
        return self._shotnoise

    @shotnoise.setter
    def shotnoise(self, value: float | None):
        self._shotnoise = value

    def has_shotnoise(self):
        return self.shotnoise is not None

    def __repr__(self):
        if self.has_shotnoise():
            return f"Tracer(name={self.name!r}, index={self.index!r}, nd={self.nd:.3e})"
        return f"{type(self).__name__}(name={self.name!r}, index={self.index!r})"
