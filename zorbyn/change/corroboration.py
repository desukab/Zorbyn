from __future__ import annotations
from dataclasses import dataclass
@dataclass(frozen=True)
class Corroboration:
    sensors:tuple[str,...]
    agreement:float
    conflict:bool
    reason:str
def assess(sensor_scores:dict[str,float],tolerance:float=.25)->Corroboration:
    if not sensor_scores:return Corroboration((),0.0,False,"no_sensor_evidence")
    vals=list(sensor_scores.values()); spread=max(vals)-min(vals)
    agreement=max(0.0,1.0-spread)
    conflict=len(vals)>1 and spread>tolerance
    reason="sensor_conflict" if conflict else ("multi_sensor_agreement" if len(vals)>1 else "single_sensor")
    return Corroboration(tuple(sorted(sensor_scores)),agreement,conflict,reason)
