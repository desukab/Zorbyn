from __future__ import annotations
from dataclasses import dataclass
from urllib.parse import urlparse
@dataclass(frozen=True)
class AssetLocator:
    key:str; href:str; media_type:str|None; access_kind:str
def classify_href(href:str)->str:
    scheme=urlparse(href).scheme.lower()
    return "http" if scheme in {"http","https"} else "s3" if scheme=="s3" else "local" if scheme in {"","file"} else "unsupported"
def select_asset(item,roles=("data","analytic","visual"))->AssetLocator:
    candidates=[]
    for key,a in item.assets.items():
        ar=set(a.roles or ())
        score=(3 if ar.intersection(roles) else 0)+(1 if a.media_type else 0)
        candidates.append((score,key,a))
    if not candidates: raise ValueError("STAC item has no assets")
    _,key,a=max(candidates,key=lambda x:x[0])
    return AssetLocator(key,a.href,a.media_type,classify_href(a.href))
