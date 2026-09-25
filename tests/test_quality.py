import numpy as np
from zorbyn.observation.quality import assess
from zorbyn.observation.normalization import robust_scale

def test_quality():
    r=assess(np.array([[1,2],[np.nan,4]])); assert r.valid_fraction==.75; assert r.acceptable

def test_robust_scale():
    x=robust_scale(np.array([0.,1.,2.,3.,4.])); assert x.min()==0 and x.max()==1
