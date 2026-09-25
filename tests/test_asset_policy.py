from types import SimpleNamespace
from zorbyn.ingestion.asset_policy import select_asset
def test_selects_data_asset():
    item=SimpleNamespace(assets={"x":SimpleNamespace(href="https://x/a",roles=["data"],media_type="image/tiff")})
    assert select_asset(item).key=="x"
