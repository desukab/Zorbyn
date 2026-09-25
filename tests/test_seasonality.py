import numpy as np
from zorbyn.change.seasonality import anomaly_score

def test_seasonal_anomaly_shape():
    x=np.tile(np.arange(12,dtype=float),2); assert anomaly_score(x,12).shape==x.shape
