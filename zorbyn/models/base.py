from __future__ import annotations
from dataclasses import dataclass,field
from typing import Any,Protocol
import numpy as np
@dataclass(frozen=True)
class Prediction:
    task:str
    score:float
    mask:np.ndarray|None=None
    metadata:dict[str,Any]=field(default_factory=dict)
class ModelAdapter(Protocol):
    name:str
    def predict(self,inputs:dict[str,np.ndarray],**kwargs:Any)->Prediction: ...
