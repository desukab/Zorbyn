from datetime import datetime,timezone
from zorbyn.provenance.evidence import make_record,stable_hash

def test_stable_hash_order_independent(): assert stable_hash({"b":2,"a":1})==stable_hash({"a":1,"b":2})
def test_record_hash(): assert len(make_record("test","memory://x",datetime.now(timezone.utc),{"x":1}).content_hash)==64
