from __future__ import annotations
from dataclasses import dataclass
from typing import Sequence

@dataclass(frozen=True)
class BacktestCase:
    cutoff: str
    predicted_event: float
    realized_event: float
    metadata: dict[str,str]

@dataclass(frozen=True)
class BacktestSummary:
    cases:int
    mae:float
    rmse:float
    bias:float

def evaluate(cases:Sequence[BacktestCase])->BacktestSummary:
    if not cases:return BacktestSummary(0,0.0,0.0,0.0)
    errors=[c.predicted_event-c.realized_event for c in cases]
    return BacktestSummary(len(cases),sum(abs(x) for x in errors)/len(errors),(sum(x*x for x in errors)/len(errors))**0.5,sum(errors)/len(errors))
