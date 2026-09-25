from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime,timedelta
@dataclass(frozen=True)
class ObservationPoint:
    observed_at:datetime
    observation_id:str
    quality:float=1.0
class ObservationTimeline:
    def __init__(self,points:list[ObservationPoint]|None=None): self.points=list(points or [])
    def ordered(self): return sorted(self.points,key=lambda x:x.observed_at)
    def gaps(self,max_gap_days:float=90):
        p=self.ordered()
        return [(a,b) for a,b in zip(p,p[1:]) if b.observed_at-a.observed_at>timedelta(days=max_gap_days)]
    def nearest(self,target:datetime,before:bool=True):
        p=[x for x in self.ordered() if (x.observed_at<=target if before else x.observed_at>=target)]
        return (max if before else min)(p,key=lambda x:x.observed_at) if p else None
