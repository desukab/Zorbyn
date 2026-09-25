from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
@dataclass(frozen=True,order=True)
class TimelineEntry:
    observed_at:datetime
    event_id:str
    event_type:str
    confidence:float
    summary:str
class EventTimeline:
    def __init__(self,entries:list[TimelineEntry]|None=None): self._entries=list(entries or [])
    def add(self,entry:TimelineEntry)->None:self._entries.append(entry)
    def ordered(self)->list[TimelineEntry]:return sorted(self._entries)
    def between(self,start:datetime,end:datetime)->list[TimelineEntry]:
        return [x for x in self.ordered() if start<=x.observed_at<=end]
