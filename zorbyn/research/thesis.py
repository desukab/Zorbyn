from __future__ import annotations
from dataclasses import dataclass,field
@dataclass
class EvidenceThesis:
    subject:str
    observations:list[str]=field(default_factory=list)
    supporting_evidence:list[str]=field(default_factory=list)
    counter_evidence:list[str]=field(default_factory=list)
    unknowns:list[str]=field(default_factory=list)
    def balance(self)->dict[str,int]:
        return {"observations":len(self.observations),"supporting":len(self.supporting_evidence),"counter":len(self.counter_evidence),"unknowns":len(self.unknowns)}
