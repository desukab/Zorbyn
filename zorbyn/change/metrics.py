from __future__ import annotations

import math
import numpy as np
from dataclasses import dataclass

@dataclass(frozen=True)
class ChangeMetrics:
    mean_delta: float
    median_delta: float
    absolute_mean_delta: float
    changed_fraction: float
    percentile_95: float

def robust_change(before: np.ndarray, after: np.ndarray, threshold: float = 0.1) -> ChangeMetrics:
    a=np.asarray(before,dtype=float); b=np.asarray(after,dtype=float)
    if a.shape != b.shape: raise ValueError("before and after must have identical shapes")
    if a.size == 0: return ChangeMetrics(0.0,0.0,0.0,0.0,0.0)
    d=(b-a).ravel(); d=d[np.isfinite(d)]
    if d.size == 0: return ChangeMetrics(math.nan,math.nan,math.nan,0.0,math.nan)
    return ChangeMetrics(float(np.mean(d)),float(np.median(d)),float(np.mean(np.abs(d))),float(np.mean(np.abs(d)>=threshold)),float(np.percentile(np.abs(d),95)))

def normalized_difference(a: np.ndarray,b: np.ndarray,epsilon: float=1e-6)->np.ndarray:
    x=np.asarray(a,dtype=float); y=np.asarray(b,dtype=float)
    if x.shape != y.shape: raise ValueError("inputs must have identical shapes")
    den=x+y
    return np.divide(x-y,den,out=np.zeros_like(den),where=np.abs(den)>epsilon)
