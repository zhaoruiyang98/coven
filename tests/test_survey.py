import pytest
import numpy as np
from coven.footprint import PeriodicBoxFootprint
from coven.tracer import GalaxyDensity
from coven.survey import GalaxyRedshiftSurvey
from coven.observables import PkMultipoles


def make_tracers(names, footprint):
    return [GalaxyDensity(name, index=name[0], footprint=footprint) for name in names]


def make_pkpoles(ells):
    from lsstypes.types import Mesh2SpectrumPole, Mesh2SpectrumPoles

    k_edges = np.arange(0.0, 0.30 + 0.01 / 2, 0.01)
    k_edges = np.column_stack([k_edges[:-1], k_edges[1:]])
    k = np.mean(k_edges, axis=-1)
    poles = [Mesh2SpectrumPole(k=k, k_edges=k_edges, num_raw=np.ones_like(k), ell=ell) for ell in ells]
    pkpoles = Mesh2SpectrumPoles(poles=poles)
    return PkMultipoles(pkpoles)


def test_galaxy_redshift_survey_dictionary_behaviour():
    footprint = PeriodicBoxFootprint(1000.0)
    tracers = make_tracers(["LRG", "ELG", "QSO"], footprint=footprint)
    survey = GalaxyRedshiftSurvey(tracers=tracers)

    # len
    assert len(survey) == 3

    # get
    assert survey["LRG"] is tracers[0]

    # update
    survey["ELG"] = GalaxyDensity("ELG", "E", footprint=footprint, shotnoise=1.0)
    assert survey["ELG"].shotnoise == 1.0

    # it is required to have unique index
    with pytest.raises(ValueError):
        survey["ELG"] = GalaxyDensity("ELG", "L", footprint=footprint)
    with pytest.raises(ValueError):
        survey["Lya"] = GalaxyDensity("Lya", "L", footprint=footprint)
    # key should match tracer.name
    with pytest.raises(ValueError):
        survey["Lya"] = GalaxyDensity("XXX", "X", footprint=footprint)

    del survey["QSO"]
    assert "QSO" not in survey


def test_galaxy_redshift_survey_set_observables():
    footprint = PeriodicBoxFootprint(1000.0)
    tracers = make_tracers(["LRG", "ELG"], footprint=footprint)
    survey = GalaxyRedshiftSurvey(tracers=tracers)

    pkpoles_LL = make_pkpoles([0, 2, 4])
    survey.set_observable("LL", pkpoles_LL)
    assert survey.observables["k:poles:LL"] is pkpoles_LL

    # replace
    pkpoles_LL_odd = make_pkpoles([1, 3, 5])
    survey.set_observable("LL", pkpoles_LL_odd)
    assert survey.observables["k:poles:LL"] is pkpoles_LL_odd

    # add more observables...
    survey.set_observable("EE", make_pkpoles([0, 2, 4]))
    survey.set_observable("LE", make_pkpoles([0, 2, 4]))
    assert len(survey.observables) == 3

    # tracer not found
    with pytest.raises(ValueError):
        survey.set_observable("QQ", make_pkpoles([0, 2, 4]))

    # delete tracer, and related observables are also automatically deleted
    del survey["ELG"]
    assert len(survey.observables) == 1
    assert survey.observables["k:poles:LL"] is pkpoles_LL_odd
