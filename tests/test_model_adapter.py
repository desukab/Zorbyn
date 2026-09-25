import numpy as np
from zorbyn.models.rule_based import RuleBasedChangeDetector

def test_rule_detector():
    p=RuleBasedChangeDetector().predict({"before":np.zeros((2,2)),"after":np.array([[0.2,0],[0,0.3]])})
    assert p.score==0.5
    assert p.mask.shape==(2,2)
