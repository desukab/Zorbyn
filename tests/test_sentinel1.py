from datetime import date
from unittest.mock import patch
from zorbyn.ingestion.sentinel1 import search_sentinel1
def test_sentinel1_collection():
    class Search:
        def items(self): return []
    class Client:
        def search(self,**kwargs):
            assert kwargs["collections"]==["sentinel-1-grd"]
            return Search()
    with patch("zorbyn.ingestion.sentinel1.Client.open",return_value=Client()):
        assert search_sentinel1([78,17,79,18],date(2025,1,1),date(2025,2,1))==[]
