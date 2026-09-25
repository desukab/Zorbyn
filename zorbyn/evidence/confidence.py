from __future__ import annotations
def combine_confidence(*values:float,correlation_penalty:float=0.0)->float:
    if not values:return 0.0
    if any(not 0<=v<=1 for v in values):raise ValueError("confidence values must be in [0,1]")
    if not 0<=correlation_penalty<=1:raise ValueError("correlation penalty must be in [0,1]")
    independent=1.0
    for v in values: independent*=1-v
    combined=1-independent
    return max(0.0,min(1.0,combined*(1-correlation_penalty)))
