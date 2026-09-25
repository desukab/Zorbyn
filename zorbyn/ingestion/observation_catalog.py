from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from zorbyn.ingestion.sentinel import search_sentinel2
from zorbyn.ingestion.sentinel1 import search_sentinel1
@dataclass(frozen=True)
class SensorObservation:
    sensor:str; item_id:str; observed_at:object; cloud_cover:float|None
def discover_observations(bbox:list[float],start:date,end:date,max_cloud:float=20):
    out=[]
    for sensor,fn in (("sentinel-2",lambda:search_sentinel2(bbox,start,end,max_cloud)),
                      ("sentinel-1",lambda:search_sentinel1(bbox,start,end))):
        for item in fn():
            p=item.properties
            out.append(SensorObservation(sensor,item.id,item.datetime,p.get("eo:cloud_cover")))
    return sorted(out,key=lambda x:(x.observed_at,x.sensor))
