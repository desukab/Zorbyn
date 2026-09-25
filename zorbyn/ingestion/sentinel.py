from __future__ import annotations
from datetime import date
from pystac_client import Client

DEFAULT_STAC="https://stac.dataspace.copernicus.eu/v1/"

def search_sentinel2(bbox:list[float],start:date,end:date,max_cloud:float=20,max_items:int=100,endpoint:str=DEFAULT_STAC):
    if len(bbox)!=4: raise ValueError("bbox must be [min_lon,min_lat,max_lon,max_lat]")
    client=Client.open(endpoint)
    search=client.search(collections=["sentinel-2-l2a"],bbox=bbox,datetime=f"{start.isoformat()}/{end.isoformat()}",query={"eo:cloud_cover":{"lte":max_cloud}},max_items=max_items)
    return list(search.items())
