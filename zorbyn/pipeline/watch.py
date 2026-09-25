from __future__ import annotations
from dataclasses import dataclass
from zorbyn.domain.models import Asset,Observation
from zorbyn.change.metrics import robust_change
@dataclass(frozen=True)
class WatchResult:
    asset_id:str; observations:int; signals:int; change_fraction:float; confidence:float
    status:str="observed"
def compare_observations(asset:Asset,before:Observation,after:Observation,before_values,after_values,threshold:float=.1)->WatchResult:
    metrics=robust_change(before_values,after_values,threshold)
    confidence=min(before.quality,after.quality)*(0.5+0.5*min(1.0,metrics.changed_fraction*2))
    signals=int(metrics.changed_fraction>0)
    return WatchResult(str(asset.asset_id),2,signals,metrics.changed_fraction,float(confidence),
                       "change_detected" if signals else "no_material_change")
