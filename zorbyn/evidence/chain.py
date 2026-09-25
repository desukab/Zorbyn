from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
import json
@dataclass(frozen=True)
class EvidenceLink:
    evidence_id:str
    parent_ids:tuple[str,...]
    statement:str
    confidence:float
    digest:str
def make_link(evidence_id,statement,parent_ids=(),confidence=0.0):
    if not 0<=confidence<=1: raise ValueError("confidence must be in [0,1]")
    payload={"evidence_id":evidence_id,"parents":list(parent_ids),"statement":statement,"confidence":confidence}
    digest=sha256(json.dumps(payload,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return EvidenceLink(evidence_id,tuple(parent_ids),statement,confidence,digest)
