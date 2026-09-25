import numpy as np
from zorbyn.observation.bands import BandSet

def test_bandset():
    b=BandSet({"red":np.zeros((2,2)),"nir":np.ones((2,2))}); b.require("red","nir"); assert b.same_shape()
