from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from typing import Any
import hashlib,json

@dataclass(frozen=True)
class ProvenanceRecord:
    source: str
    locator: str
    retrieved_at: datetime
    content_hash: str
    metadata: dict[str,Any]

def stable_hash(payload:Any)->str:
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()

def make_record(source:str,locator:str,retrieved_at:datetime,payload:Any,metadata:dict[str,Any]|None=None)->ProvenanceRecord:
    return ProvenanceRecord(source,locator,retrieved_at,stable_hash(payload),metadata or {})
