from __future__ import annotations
import numpy as np
from .base import Prediction
class RuleBasedChangeDetector:
    name="rule-based-change-v1"
    def predict(self,inputs,threshold:float=0.15,**kwargs)->Prediction:
        before=np.asarray(inputs["before"],dtype=float); after=np.asarray(inputs["after"],dtype=float)
        if before.shape!=after.shape: raise ValueError("before and after shapes differ")
        delta=np.abs(after-before)
        mask=delta>=threshold
        return Prediction("change_detection",float(mask.mean()) if mask.size else 0.0,mask,{"threshold":threshold})
