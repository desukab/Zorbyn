from __future__ import annotations
import numpy as np

def robust_scale(array,low:float=2,high:float=98):
    x=np.asarray(array,dtype=float)
    finite=x[np.isfinite(x)]
    if finite.size==0:return np.zeros_like(x)
    lo,hi=np.percentile(finite,[low,high])
    if hi<=lo:return np.zeros_like(x)
    return np.clip((x-lo)/(hi-lo),0,1)
