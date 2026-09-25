from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from typing import Iterable
from .stac_catalog import CatalogItem,normalize_item

@dataclass(frozen=True)
class ObservationCandidate:
    item:CatalogItem
    rank:float

def rank_items(items:Iterable[object],max_cloud:float=20)->list[ObservationCandidate]:
    candidates=[]
    for raw in items:
        item=normalize_item(raw)
        cloud=100.0 if item.cloud_cover is None else float(item.cloud_cover)
        if cloud>max_cloud: continue
        candidates.append(ObservationCandidate(item,1.0-cloud/100.0))
    return sorted(candidates,key=lambda x:(x.item.observed_at,-x.rank))
