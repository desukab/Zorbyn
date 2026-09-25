from __future__ import annotations
import math

def calibrate_confidence(raw: float, reliability: float = 1.0, evidence_count: int = 1) -> float:
    """Conservatively calibrate a detector score using reliability and corroboration."""
    raw=max(0.0,min(1.0,float(raw)))
    reliability=max(0.0,min(1.0,float(reliability)))
    corroboration=1.0-math.exp(-max(0,evidence_count)/3.0)
    return max(0.0,min(1.0,raw*reliability*(0.5+0.5*corroboration)))
