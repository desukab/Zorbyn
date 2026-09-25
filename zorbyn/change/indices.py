from __future__ import annotations
import numpy as np
from .metrics import normalized_difference

def ndvi(nir: np.ndarray, red: np.ndarray)->np.ndarray: return normalized_difference(nir,red)
def ndwi(green: np.ndarray, nir: np.ndarray)->np.ndarray: return normalized_difference(green,nir)
def ndbi(swir: np.ndarray, nir: np.ndarray)->np.ndarray: return normalized_difference(swir,nir)
def vegetation_change(before_nir,before_red,after_nir,after_red)->np.ndarray: return ndvi(after_nir,after_red)-ndvi(before_nir,before_red)
