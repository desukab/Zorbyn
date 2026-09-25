from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from scipy import ndimage
@dataclass(frozen=True)
class ChangeObject:
    label:int
    area_pixels:int
    centroid:tuple[float,float]
    score:float

def extract_objects(mask,score=None,min_pixels:int=4)->list[ChangeObject]:
    labels,count=ndimage.label(np.asarray(mask,dtype=bool))
    out=[]
    scores=np.asarray(score) if score is not None else None
    for label in range(1,count+1):
        ys,xs=np.where(labels==label)
        if len(xs)<min_pixels:continue
        value=float(np.mean(scores[ys,xs])) if scores is not None else 1.0
        out.append(ChangeObject(label,len(xs),(float(ys.mean()),float(xs.mean())),value))
    return out
