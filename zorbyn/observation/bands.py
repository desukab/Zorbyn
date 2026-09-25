from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping
import numpy as np
@dataclass(frozen=True)
class BandSet:
    bands:Mapping[str,np.ndarray]
    def require(self,*names:str)->None:
        missing=[n for n in names if n not in self.bands]
        if missing: raise KeyError(f"missing bands: {missing}")
    def same_shape(self)->bool:
        shapes={np.asarray(v).shape for v in self.bands.values()}; return len(shapes)<=1
