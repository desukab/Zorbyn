from __future__ import annotations
from dataclasses import dataclass
import numpy as np
@dataclass(frozen=True)
class TemporalEvidence:
    score:np.ndarray
    support:np.ndarray
    observations:int
def aggregate(scores):
    arrays=[np.asarray(x,dtype=float) for x in scores]
    if not arrays: raise ValueError("at least one score surface is required")
    shape=arrays[0].shape
    if any(x.shape!=shape for x in arrays): raise ValueError("score surfaces must share shape")
    stack=np.stack(arrays)
    valid=np.isfinite(stack)
    support=valid.sum(axis=0)
    score=np.nanmedian(stack,axis=0)
    return TemporalEvidence(score,support,len(arrays))
