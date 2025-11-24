from __future__ import annotations
from lsstypes.types import Mesh2SpectrumPoles


class PkMultipoles:
    space = "k"
    kind = "poles"
    basis = "legendre"

    def __init__(self, poles: Mesh2SpectrumPoles):
        self.poles = poles.clone()
