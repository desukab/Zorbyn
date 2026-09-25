from zorbyn.evidence.ranking import score_evidence

def test_evidence_score_bounded():
    s=score_evidence(1,1,1,1); assert s.score==1

def test_evidence_weights_are_deterministic():
    assert score_evidence(.8,.6,.9,.5).score==.715
