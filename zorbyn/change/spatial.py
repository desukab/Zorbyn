from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from scipy import ndimage
@dataclass(frozen=True)
class SpatialChange:
    mask:np.ndarray
    labels:np.ndarray
    objects:int
    area_pixels:tuple[int,...]
def clean_change(mask,min_pixels:int=4,connectivity:int=2)->SpatialChange:
    x=np.asarray(mask,dtype=bool)
    if x.ndim!=2: raise ValueError("change mask must be 2D")
    structure=ndimage.generate_binary_structure(2,connectivity)
    labels,n=ndimage.label(x,structure)
    sizes=np.bincount(labels.ravel())
    keep=sizes>=min_pixels; keep[0]=False
    cleaned=keep[labels]
    labels2,n2=ndimage.label(cleaned,structure)
    areas=tuple(int(v) for v in np.bincount(labels2.ravel())[1:])
    return SpatialChange(cleaned,labels2,n2,areas)
