from __future__ import annotations
from dataclasses import dataclass,field
from datetime import datetime
from typing import Any
@dataclass
class AssetPassport:
    asset_id:str
    name:str
    asset_type:str
    geometry:dict[str,Any]
    created_at:datetime
    observations:list[str]=field(default_factory=list)
    events:list[str]=field(default_factory=list)
    evidence:list[str]=field(default_factory=list)
    metadata:dict[str,Any]=field(default_factory=dict)
    def add_observation(self,observation_id:str)->None:
        if observation_id not in self.observations:self.observations.append(observation_id)
    def add_event(self,event_id:str)->None:
        if event_id not in self.events:self.events.append(event_id)
    def add_evidence(self,evidence_id:str)->None:
        if evidence_id not in self.evidence:self.evidence.append(evidence_id)
