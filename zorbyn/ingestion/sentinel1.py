from __future__ import annotations
from datetime import date
from pystac_client import Client
DEFAULT_STAC="https://stac.dataspace.copernicus.eu/v1/"
def search_sentinel1(bbox:list[float],start:date,end:date,max_items:int=100,endpoint:str=DEFAULT_STAC):
    if len(bbox)!=4: raise ValueError("bbox must be [min_lon,min_lat,max_lon,max_lat]")
    client=Client.open(endpoint)
    return list(client.search(collections=["sentinel-1-grd"],bbox=bbox,
        datetime=f"{start.isoformat()}/{end.isoformat()}",
        sortby=["+datetime"],fields={"exclude":["geometry"]},max_items=max_items).items())
