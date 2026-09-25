from zorbyn.evidence.chain import make_link
def test_digest_stable():
    assert make_link("e","claim",("a",),.8).digest==make_link("e","claim",("a",),.8).digest
