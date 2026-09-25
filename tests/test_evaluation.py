import numpy as np
from zorbyn.evaluation.metrics import mae,rmse,binary_precision_recall

def test_metrics():
    assert mae([1,2],[2,2])==.5
    assert rmse([1,2],[2,2])==np.sqrt(.5)
    assert binary_precision_recall([1,1,0,0],[1,0,1,0])==(0.5,0.5)
