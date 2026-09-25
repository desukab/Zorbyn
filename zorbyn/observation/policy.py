from __future__ import annotations
from dataclasses import dataclass
@dataclass(frozen=True)
class QualityPolicy:
    min_quality:float=.35
    max_cloud:float=80.0
    min_confidence:float=.40
    def accept(self,quality:float,cloud_cover:float|None)->bool:
        if quality<self.min_quality:return False
        return cloud_cover is None or cloud_cover<=self.max_cloud
