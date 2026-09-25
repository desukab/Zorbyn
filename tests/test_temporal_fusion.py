import numpy as np
from zorbyn.change.temporal_fusion import aggregate
def test_aggregate():
    r=aggregate([np.ones((2,2)),np.zeros((2,2))])
    assert r.support.tolist()==[[2,2],[2,2]]
