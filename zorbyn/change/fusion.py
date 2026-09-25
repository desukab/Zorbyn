from __future__ import annotations
from dataclasses import dataclass
import numpy as np
@dataclass(frozen=True)
class FusedChange:
    score:np.ndarray
    agreement:np.ndarray
    sensors:int

def fuse_scores(scores:list[np.ndarray],weights:list[float]|None=None)->FusedChange:
    if not scores: raise ValueError("at least one score is required")
    arrays=[np.asarray(x,dtype=float) for x in scores]
    if len({x.shape for x in arrays})!=1: raise ValueError("score shapes differ")
    w=np.ones(len(arrays)) if weights is None else np.asarray(weights,dtype=float)
    if w.shape!=(len(arrays),) or np.any(w<0) or w.sum()==0: raise ValueError("invalid weights")
    stack=np.stack(arrays); score=np.average(stack,axis=0,weights=w)
    agreement=np.mean(stack>=.5,axis=0)
    return FusedChange(score,agreement,len(arrays))
