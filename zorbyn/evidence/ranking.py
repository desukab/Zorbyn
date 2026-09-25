from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class EvidenceScore:
    source_quality:float
    temporal_fit:float
    spatial_fit:float
    independent_support:float
    score:float

def score_evidence(source_quality:float,temporal_fit:float,spatial_fit:float,independent_support:float)->EvidenceScore:
    values=[max(0,min(1,float(x))) for x in (source_quality,temporal_fit,spatial_fit,independent_support)]
    score=.30*values[0]+.25*values[1]+.25*values[2]+.20*values[3]
    return EvidenceScore(*values,score)
