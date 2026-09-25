from __future__ import annotations
import numpy as np

def seasonal_baseline(values,period:int=12):
    x=np.asarray(values,dtype=float)
    if x.ndim!=1 or x.size<period: raise ValueError("need a 1-D series with at least one full period")
    baseline=np.full_like(x,np.nan)
    for phase in range(period):
        idx=np.arange(phase,x.size,period)
        baseline[idx]=np.nanmedian(x[idx])
    return baseline

def anomaly_score(values,period:int=12):
    x=np.asarray(values,dtype=float); baseline=seasonal_baseline(x,period)
    scale=np.nanmedian(np.abs(x-baseline)); scale=max(float(scale),1e-6)
    return (x-baseline)/scale
