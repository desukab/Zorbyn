import numpy as np
from zorbyn.observation.cube import ObservationCube
def test_cube():
    c=ObservationCube((1,2),np.zeros((2,3,3)),("a","b"))
    assert c.count==2
