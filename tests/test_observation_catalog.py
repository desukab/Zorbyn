from datetime import date,datetime,timezone
from unittest.mock import patch
from zorbyn.ingestion.observation_catalog import discover_observations
class I:
    def __init__(self,i,s): self.id=i; self.datetime=datetime(2025,1,s,tzinfo=timezone.utc); self.properties={}
def test_combines_sensors():
    with patch("zorbyn.ingestion.observation_catalog.search_sentinel2",return_value=[I("s2",2)]), patch("zorbyn.ingestion.observation_catalog.search_sentinel1",return_value=[I("s1",1)]):
        r=discover_observations([78,17,79,18],date(2025,1,1),date(2025,1,3))
    assert [x.sensor for x in r]==["sentinel-1","sentinel-2"]
