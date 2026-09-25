from __future__ import annotations
from dataclasses import dataclass,field
from typing import Any
@dataclass(frozen=True)
class PipelineResult:
    status:str
    observations:int
    usable_observations:int
    events:int
    evidence:int
    warnings:tuple[str,...]=()
    metadata:dict[str,Any]=field(default_factory=dict)
    @property
    def is_actionable(self)->bool:return self.status=="complete" and self.events>0 and self.evidence>0
