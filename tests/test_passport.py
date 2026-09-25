from datetime import datetime,timezone
from zorbyn.assets.passport import AssetPassport
def test_passport_links():
    p=AssetPassport("a","site","property",{"type":"Point"},datetime.now(timezone.utc))
    p.add_observation("o");p.add_event("e");p.add_evidence("v")
    assert p.observations==["o"] and p.events==["e"] and p.evidence==["v"]
