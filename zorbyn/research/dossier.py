from __future__ import annotations
from dataclasses import dataclass,field
from typing import Any
@dataclass
class ResearchDossier:
    subject:str
    observations:list[dict[str,Any]]=field(default_factory=list)
    events:list[dict[str,Any]]=field(default_factory=list)
    evidence:list[dict[str,Any]]=field(default_factory=list)
    unknowns:list[str]=field(default_factory=list)
    counterpoints:list[str]=field(default_factory=list)
    def completeness(self)->float:
        sections=[self.observations,self.events,self.evidence]
        return sum(bool(x) for x in sections)/len(sections)
