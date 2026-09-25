import numpy as np
from datetime import datetime,timedelta,timezone
from zorbyn.change.indices import ndvi
from zorbyn.change.metrics import robust_change
from zorbyn.change.temporal import TemporalPoint,detect_breakpoints

def test_ndvi_is_bounded():
    result=ndvi(np.array([0.8,0.6]),np.array([0.2,0.3])); assert np.all(result<=1); assert np.all(result>=-1)

def test_change_fraction():
    result=robust_change(np.zeros((2,2)),np.array([[0.2,0.0],[0.3,0.4]]),0.1); assert result.changed_fraction==0.75

def test_breakpoint_detection():
    base=datetime(2025,1,1,tzinfo=timezone.utc); points=[TemporalPoint(base+timedelta(days=i),0.1 if i<3 else 0.7) for i in range(6)]
    result=detect_breakpoints(points,0.2); assert len(result)==1; assert result[0].direction=="increase"
