from __future__ import annotations
from collections.abc import Mapping, MutableMapping, Sequence
from typing import Any

from coven.observables import PkMultipoles
from coven.tracer import GalaxyDensity


def format_tname(tname: str, observable, name2index: Mapping[str, str], index2name: Mapping[str, str]):
    if isinstance(observable, PkMultipoles):
        if tname in name2index:
            return name2index[tname] * 2
        if len(tname) == 2:
            for index in tname:
                if index not in index2name:
                    raise ValueError(f"tracer index {index} not defined in survey")
            return tname
        raise ValueError(f"ilegal tname `{tname}`")
    raise NotImplementedError(f"unsupported observable {observable}")


class GalaxyRedshiftSurvey(MutableMapping[str, GalaxyDensity]):
    def __init__(self, tracers: Sequence[GalaxyDensity] = (), name="survey"):
        self.name = name
        self.tracers = {tracer.name: tracer for tracer in tracers}
        self.observables: dict[str, Any] = {}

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

    @property
    def tracers_name2index(self):
        return {name: tracer.index for name, tracer in self.tracers.items()}

    @property
    def tracers_index2name(self):
        return {tracer.index: name for name, tracer in self.tracers.items()}

    def set_observable(self, tname, observable):
        name = self.format_observable_name(tname, observable)
        self.observables[name] = observable

    def format_observable_name(self, tname, observable):
        tname = format_tname(tname, observable, self.tracers_name2index, self.tracers_index2name)
        if isinstance(observable, PkMultipoles):
            return f"{observable.space}:{observable.kind}:{tname}"
        else:
            return f"{observable.space}:{observable.kind}:{observable.basis}:{tname}"

    def __getitem__(self, key: str):
        return self.tracers[key]

    def __setitem__(self, key: str, value: GalaxyDensity):
        self.tracers = self.tracers | {key: value}

    def __delitem__(self, key: str):
        index = self.tracers_name2index[key]
        del self.tracers[key]
        self.observables = {
            name: observable for name, observable in self.observables.items() if index not in name.rsplit(":")[-1]
        }

    def __iter__(self):
        return iter(self.tracers)

    def __len__(self) -> int:
        return len(self.tracers)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, tracers={[tracer.name for tracer in self.values()]})"
