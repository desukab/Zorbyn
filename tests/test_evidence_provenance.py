from datetime import datetime,timezone
from zorbyn.evidence.provenance import EvidenceRef
def test_evidence_validation():
    e=EvidenceRef("e","stac://item",datetime.now(timezone.utc),"stac",.9)
    assert e.validate() is e
