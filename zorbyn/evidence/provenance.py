from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
@dataclass(frozen=True)
class EvidenceRef:
    evidence_id:str; source_uri:str; observed_at:datetime; method:str; confidence:float
    def validate(self):
        if not self.evidence_id or not self.source_uri: raise ValueError("evidence identity and source are required")
        if not 0<=self.confidence<=1: raise ValueError("confidence must be between 0 and 1")
        return self
