from datetime import datetime,timezone
from zorbyn.observation.pairs import make_pair
class O:
    def __init__(self,i,d):self.observation_id=i;self.observed_at=d
def test_pair():
    z=timezone.utc;p=make_pair(O("a",datetime(2024,1,1,tzinfo=z)),O("b",datetime(2024,2,1,tzinfo=z)))
    assert p.before_id=="a" and round(p.elapsed_days)==31
