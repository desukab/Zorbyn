from types import SimpleNamespace
from zorbyn.pipeline.engine import ObservationEngine
def test_empty_is_blocked():
    r=ObservationEngine().process([])
    assert r.status=="blocked" and "no_observations" in r.warnings
def test_quality_gate():
    r=ObservationEngine().process([SimpleNamespace(quality=.1,cloud_cover=5)])
    assert r.status=="blocked" and r.usable_observations==0
def test_good_observation_ready():
    r=ObservationEngine().process([SimpleNamespace(quality=.9,cloud_cover=10)])
    assert r.status=="ready" and r.usable_observations==1
