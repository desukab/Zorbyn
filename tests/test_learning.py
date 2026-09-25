from zorbyn.learning.calibration import calibrate_confidence

def test_calibration_stays_bounded():
    assert 0<=calibrate_confidence(2,2,20)<=1

def test_more_evidence_does_not_reduce_score():
    assert calibrate_confidence(.8,1,5)>=calibrate_confidence(.8,1,1)
