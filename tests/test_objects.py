import numpy as np
from zorbyn.change.objects import extract_objects

def test_extract_objects():
    m=np.zeros((6,6),bool); m[1:3,1:3]=1; assert len(extract_objects(m,min_pixels=2))==1
