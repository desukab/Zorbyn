from zorbyn.evidence.confidence import combine_confidence
def test_combines(): assert combine_confidence(.8,.8)>.8
def test_penalty(): assert combine_confidence(.8,.8,correlation_penalty=.5)<combine_confidence(.8,.8)
