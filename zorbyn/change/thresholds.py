from __future__ import annotations
from dataclasses import dataclass
import numpy as np
@dataclass(frozen=True)
class ThresholdResult:
    mask:np.ndarray
    threshold:float
    changed_fraction:float
def adaptive_threshold(score,quantile=.9,min_threshold=.1,max_threshold=.95):
    x=np.asarray(score,dtype=float); valid=x[np.isfinite(x)]
    if valid.size==0: raise ValueError("no finite scores")
    t=float(np.clip(np.quantile(valid,quantile),min_threshold,max_threshold))
    mask=np.isfinite(x)&(x>=t)
    return ThresholdResult(mask,t,float(mask.mean()))
