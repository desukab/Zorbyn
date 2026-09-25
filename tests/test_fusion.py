import numpy as np
from zorbyn.change.fusion import fuse_scores

def test_fusion_agreement():
    r=fuse_scores([np.array([[1,.0]]),np.array([[1,1]])]); assert np.allclose(r.score,[[1,.5]]); assert r.agreement[0,0]==1
