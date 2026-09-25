from __future__ import annotations
from dataclasses import dataclass
import numpy as np
@dataclass(frozen=True)
class QualityReport:
    valid_fraction:float
    nodata_fraction:float
    mean:float
    std:float
    acceptable:bool

def assess(array,minimum_valid:float=.7)->QualityReport:
    x=np.asarray(array,dtype=float)
    valid=np.isfinite(x)
    vf=float(valid.mean()) if x.size else 0.0
    values=x[valid]
    return QualityReport(vf,1-vf,float(values.mean()) if values.size else float("nan"),float(values.std()) if values.size else float("nan"),vf>=minimum_valid)
