import numpy as np
from zorbyn.change.spatial import clean_change
def test_removes_small_components():
    x=np.zeros((5,5),bool);x[0,0]=1;x[2:4,2:4]=1
    r=clean_change(x,4);assert r.objects==1 and r.area_pixels==(4,)
