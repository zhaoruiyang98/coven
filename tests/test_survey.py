import pytest
from coven.footprint import PeriodicBoxFootprint
from coven.tracer import GalaxyDensity
from coven.survey import GalaxyRedshiftSurvey


def make_tracers(names, footprint):
    return [GalaxyDensity(name, index=name[0], footprint=footprint) for name in names]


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
