import pytest
from zorbyn.ingestion.retry import retry
def test_retry_recovers():
    state={"n":0}
    def op():
        state["n"]+=1
        if state["n"]<3: raise RuntimeError("temporary")
        return 7
    assert retry(op,attempts=3,delay=0)==7
def test_retry_rejects_attempts(): 
    with pytest.raises(ValueError): retry(lambda:1,attempts=0)
