from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import rasterio
@dataclass(frozen=True)
class RasterRead:
    data: object
    transform: object
    crs: object
    bounds: tuple[float,float,float,float]
    source: str
def read_asset(href:str,band:int=1,window=None)->RasterRead:
    if not href: raise ValueError("asset href is required")
    try:
        with rasterio.open(href) as src:
            if band<1 or band>src.count: raise ValueError("band outside raster")
            data=src.read(band,window=window)
            bounds=src.bounds if window is None else rasterio.windows.bounds(window,src.transform)
            transform=src.transform if window is None else src.window_transform(window)
            return RasterRead(data,transform,src.crs,(bounds.left,bounds.bottom,bounds.right,bounds.top),href)
    except Exception as exc:
        raise RuntimeError(f"unable to read raster asset: {href}") from exc
