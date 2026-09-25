from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
from shapely.geometry.base import BaseGeometry
from shapely.wkb import dumps

@dataclass(frozen=True)
class AssetKey:
    key:str
    namespace:str="zorbyn"

def canonical_asset_key(geometry:BaseGeometry,namespace:str="zorbyn")->AssetKey:
    normalized=dumps(geometry,output_dimension=2,hex=False)
    digest=sha256(normalized).hexdigest()[:32]
    return AssetKey(f"{namespace}:asset:{digest}",namespace)
