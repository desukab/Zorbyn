from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from typing import Any

@dataclass(frozen=True)
class CatalogItem:
    item_id:str
    collection:str
    observed_at:datetime
    cloud_cover:float|None
    assets:dict[str,str]
    properties:dict[str,Any]

def normalize_item(item:Any)->CatalogItem:
    props=dict(getattr(item,"properties",{}) or {})
    dt=getattr(item,"datetime",None)
    if dt is None: raise ValueError("STAC item has no datetime")
    assets={name:str(asset.href) for name,asset in getattr(item,"assets",{}).items() if getattr(asset,"href",None)}
    return CatalogItem(str(item.id),str(getattr(item,"collection_id",None) or ""),dt,props.get("eo:cloud_cover"),assets,props)
