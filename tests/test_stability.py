import numpy as np
from zorbyn.change.stability import temporal_stability
def test_stable_signal():
    ratio,support,stable=temporal_stability(np.array([[.8,.1],[.9,.2],[.7,.1]]))
    assert stable[0,0] and not stable[0,1]
