from __future__ import annotations
import numpy as np

def mae(y_true,y_pred)->float:
    a=np.asarray(y_true,dtype=float); b=np.asarray(y_pred,dtype=float)
    if a.shape!=b.shape: raise ValueError("shape mismatch")
    return float(np.mean(np.abs(a-b)))

def rmse(y_true,y_pred)->float:
    a=np.asarray(y_true,dtype=float); b=np.asarray(y_pred,dtype=float)
    if a.shape!=b.shape: raise ValueError("shape mismatch")
    return float(np.sqrt(np.mean((a-b)**2)))

def binary_precision_recall(y_true,y_pred)->tuple[float,float]:
    t=np.asarray(y_true,dtype=bool); p=np.asarray(y_pred,dtype=bool)
    tp=np.count_nonzero(t&p); fp=np.count_nonzero(~t&p); fn=np.count_nonzero(t&~p)
    return (float(tp/(tp+fp)) if tp+fp else 0.0,float(tp/(tp+fn)) if tp+fn else 0.0)
