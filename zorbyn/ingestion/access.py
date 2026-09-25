from __future__ import annotations
from dataclasses import dataclass
from urllib.parse import urlparse
@dataclass(frozen=True)
class AssetLocator:
    href:str
    media_type:str|None=None
    role:str|None=None
    authenticated:bool=False
def classify_href(href:str)->str:
    scheme=urlparse(href).scheme.lower()
    if scheme in {"http","https"}: return "http"
    if scheme=="s3": return "s3"
    if scheme=="file" or not scheme: return "local"
    return "unsupported"
def locate_item_asset(item,preferred_roles=("data","visual","analytic")):
    candidates=[]
    for key,asset in item.assets.items():
        roles=set(asset.roles or ())
        score=(3 if roles.intersection(preferred_roles) else 0)+(1 if asset.media_type else 0)
        candidates.append((score,key,asset))
    if not candidates: raise ValueError("STAC item has no assets")
    _,key,asset=max(candidates,key=lambda x:x[0])
    return AssetLocator(asset.href,asset.media_type,key,classify_href(asset.href)=="http")
