from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from typing import Sequence
import numpy as np

@dataclass(frozen=True)
class TemporalPoint:
    timestamp: datetime
    value: float

@dataclass(frozen=True)
class Breakpoint:
    timestamp: datetime
    score: float
    direction: str

def detect_breakpoints(points: Sequence[TemporalPoint], min_jump: float=0.15)->list[Breakpoint]:
    ordered=sorted(points,key=lambda p:p.timestamp)
    if len(ordered)<2:return []
    values=np.asarray([p.value for p in ordered],dtype=float)
    scale=max(float(np.nanstd(values)),1e-6)
    out=[]
    for i in range(1,len(ordered)):
        jump=float(values[i]-values[i-1])
        if abs(jump)>=min_jump: out.append(Breakpoint(ordered[i].timestamp,abs(jump)/scale,"increase" if jump>0 else "decrease"))
    return out
