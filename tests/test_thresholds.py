import numpy as np
from zorbyn.change.thresholds import adaptive_threshold
def test_threshold(): 
    r=adaptive_threshold(np.array([.1,.2,.8,.9]))
    assert r.changed_fraction>0 and r.threshold>=.1
