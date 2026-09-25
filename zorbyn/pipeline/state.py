from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
class PipelineState(str,Enum):
    DISCOVERING="discovering"; OBSERVING="observing"; ANALYZING="analyzing"; PROVING="proving"; COMPLETE="complete"; BLOCKED="blocked"; CONFLICT="conflict"
@dataclass(frozen=True)
class StateTransition:
    before:PipelineState; after:PipelineState; reason:str
ALLOWED={
PipelineState.DISCOVERING:{PipelineState.OBSERVING,PipelineState.BLOCKED},
PipelineState.OBSERVING:{PipelineState.ANALYZING,PipelineState.BLOCKED},
PipelineState.ANALYZING:{PipelineState.PROVING,PipelineState.CONFLICT,PipelineState.BLOCKED},
PipelineState.PROVING:{PipelineState.COMPLETE,PipelineState.CONFLICT,PipelineState.BLOCKED},
}
def transition(before,after,reason="")->StateTransition:
    if after not in ALLOWED.get(before,set()): raise ValueError(f"invalid transition: {before}->{after}")
    return StateTransition(before,after,reason)
