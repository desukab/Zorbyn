from datetime import date
from typing import Any

from pystac_client import Client

from zorbyn.config import settings


def search_sentinel2(
    start: date,
    end: date,
    bbox: list[float] | None = None,
    max_cloud_cover: float = 30.0,
    limit: int = 100,
) -> list[dict[str, Any]]:
    """Search Copernicus STAC for Sentinel-2 L2A observations.

    Returns normalized metadata only; downloading imagery is deliberately a
    separate operation so discovery remains cheap and cacheable.
    """
    if bbox is None:
        bbox = [
            settings.hyderabad_min_lon,
            settings.hyderabad_min_lat,
            settings.hyderabad_max_lon,
            settings.hyderabad_max_lat,
        ]
    catalog = Client.open(settings.copernicus_stac_url)
    search = catalog.search(
        collections=["sentinel-2-l2a"],
        bbox=bbox,
        datetime=f"{start.isoformat()}/{end.isoformat()}",
        query={"eo:cloud_cover": {"lte": max_cloud_cover}},
        sortby=["+datetime", "+properties.eo:cloud_cover"],
        fields={"exclude": ["geometry"]},
        max_items=limit,
    )
    results: list[dict[str, Any]] = []
    for item in search.items():
        results.append({
            "id": item.id,
            "datetime": item.datetime.isoformat() if item.datetime else None,
            "cloud_cover": item.properties.get("eo:cloud_cover"),
            "bbox": item.bbox,
            "collection": item.collection_id,
            "assets": sorted(item.assets.keys()),
        })
    return results
