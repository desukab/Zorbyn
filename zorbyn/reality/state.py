from __future__ import annotations
from dataclasses import dataclass
@dataclass(frozen=True)
class RealityState:
    label:str
    confidence:float
    evidence_count:int
    conflicts:int=0
    def __post_init__(self):
        if not 0<=self.confidence<=1:raise ValueError("confidence must be in [0,1]")
        if self.evidence_count<0 or self.conflicts<0:raise ValueError("counts cannot be negative")
    @property
    def qualified(self)->bool:return self.evidence_count>0 and self.conflicts==0 and self.confidence>=.5
