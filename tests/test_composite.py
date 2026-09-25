import numpy as np
from zorbyn.observation.composite import median_composite

def test_median_composite():
    c=median_composite([np.array([[1.,2.]]),np.array([[3.,4.]]),np.array([[2.,3.]])])
    assert np.allclose(c.data,[[2.,3.]]) and c.source_count==3
