from __future__ import annotations
from collections.abc import Mapping, MutableMapping, Sequence

from coven.tracer import GalaxyDensity


class GalaxyRedshiftSurvey(MutableMapping[str, GalaxyDensity]):
    def __init__(self, tracers: Sequence[GalaxyDensity] = (), name="survey"):
        self.name = name
        self.tracers = {tracer.name: tracer for tracer in tracers}

    @property
    def tracers(self):
        return self._tracers

    @tracers.setter
    def tracers(self, tracers: Mapping[str, GalaxyDensity]):
        for key, value in tracers.items():
            if value.name != key:
                raise ValueError(f"key name {key!r} does not match value {value}")
        indices = {}
        for key, value in tracers.items():
            indices.setdefault(value.index, [])
            indices[value.index] += [value.name]
        for index, names in indices.items():
            if len(names) != 1:
                raise ValueError(f"duplicated index {index!r} is not allowed (used by {names!r})")
        self._tracers = dict(tracers)

    def __getitem__(self, key: str):
        return self.tracers[key]

    def __setitem__(self, key: str, value: GalaxyDensity):
        self.tracers = self.tracers | {key: value}

    def __delitem__(self, key: str):
        del self.tracers[key]

    def __iter__(self):
        return iter(self.tracers)

    def __len__(self) -> int:
        return len(self.tracers)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, tracers={[tracer.name for tracer in self.values()]})"
