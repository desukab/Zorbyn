from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable
from zorbyn.domain.models import Signal,Event,EventType,SignalType

@dataclass(frozen=True)
class FusedEvent:
    event:Event
    rationale:str

def fuse_signals(signals:Iterable[Signal])->list[FusedEvent]:
    ordered=sorted(signals,key=lambda s:s.observed_at)
    out=[]
    for s in ordered:
        if s.signal_type==SignalType.CONSTRUCTION:
            kind=EventType.CONSTRUCTION_PROGRESS
        elif s.signal_type==SignalType.DEMOLITION:
            kind=EventType.DEMOLITION
        elif s.signal_type==SignalType.ROAD:
            kind=EventType.ROAD_CHANGE
        else:
            kind=EventType.LAND_COVER_CHANGE
        event=Event(s.asset_id,kind,s.observed_at,None,s.confidence,(s.signal_id,))
        out.append(FusedEvent(event,f"single-source signal from {s.detector}"))
    return out
