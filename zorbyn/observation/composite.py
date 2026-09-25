from __future__ import annotations
import numpy as np
from dataclasses import dataclass
from typing import Sequence
from .quality import assess

@dataclass(frozen=True)
class Composite:
    data:np.ndarray
    source_count:int
    valid_fraction:float

def median_composite(arrays:Sequence[np.ndarray])->Composite:
    if not arrays: raise ValueError("at least one observation is required")
    shapes={np.asarray(a).shape for a in arrays}
    if len(shapes)!=1: raise ValueError("all observations must have the same shape")
    stack=np.asarray(arrays,dtype=float)
    data=np.nanmedian(stack,axis=0)
    return Composite(data,len(arrays),assess(data).valid_fraction)
