import numpy as np
from shapely.geometry import box
from zorbyn.domain.models import Asset,Observation
from zorbyn.pipeline.watch import compare_observations
from datetime import datetime,timezone

def test_watch_pipeline():
    a=Asset("test",box(0,0,1,1)); t=datetime.now(timezone.utc)
    before=Observation(a.asset_id,t,"test",quality=.9); after=Observation(a.asset_id,t,"test",quality=.8)
    r=compare_observations(a,before,after,np.zeros((4,4)),np.ones((4,4))*.2,.1)
    assert r.observations==2 and r.change_fraction==1
