from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import rasterio
from rasterio.windows import from_bounds

@dataclass(frozen=True)
class RasterTile:
    data: np.ndarray
    transform: object
    crs: str | None
    bounds: tuple[float,float,float,float]
    path: str

def read_raster(path: str | Path, bounds: tuple[float,float,float,float] | None = None) -> RasterTile:
    p=Path(path)
    with rasterio.open(p) as src:
        window=None if bounds is None else from_bounds(*bounds, transform=src.transform)
        data=src.read(window=window)
        transform=src.window_transform(window) if window is not None else src.transform
        b=src.bounds if window is None else rasterio.windows.bounds(window, src.transform)
        return RasterTile(data, transform, str(src.crs) if src.crs else None,
                          (b.left,b.bottom,b.right,b.top), str(p))
