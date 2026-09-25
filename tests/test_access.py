from types import SimpleNamespace
from zorbyn.ingestion.access import locate_item_asset,classify_href
def test_classify(): assert classify_href("https://x/a.tif")=="http"
def test_locate():
    item=SimpleNamespace(assets={"a":SimpleNamespace(href="https://x/a.tif",roles=["data"],media_type="image/tiff")})
    x=locate_item_asset(item); assert x.href.endswith(".tif") and x.role=="a"
