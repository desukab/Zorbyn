from __future__ import annotations
import numpy as np
def temporal_stability(scores,threshold=.5,min_support=2):
    x=np.asarray(scores,dtype=float)
    if x.ndim<2: raise ValueError("scores require time dimension")
    valid=np.isfinite(x)
    support=valid.sum(axis=0)
    positive=((x>=threshold)&valid).sum(axis=0)
    ratio=np.divide(positive,support,out=np.zeros_like(positive,dtype=float),where=support>0)
    return ratio, support, (ratio>=.5)&(support>=min_support)
