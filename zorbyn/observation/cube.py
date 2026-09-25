from __future__ import annotations
from dataclasses import dataclass
import numpy as np
@dataclass(frozen=True)
class ObservationCube:
    times:tuple[object,...]
    values:np.ndarray
    sources:tuple[str,...]
    def __post_init__(self):
        if self.values.ndim<3: raise ValueError("cube requires time plus spatial dimensions")
        if self.values.shape[0]!=len(self.times): raise ValueError("time dimension mismatch")
        if len(self.sources)!=len(self.times): raise ValueError("source dimension mismatch")
    @property
    def count(self): return len(self.times)
    def pair(self,i:int,j:int):
        if not 0<=i<self.count or not 0<=j<self.count: raise IndexError("observation index out of range")
        return self.values[i],self.values[j]
