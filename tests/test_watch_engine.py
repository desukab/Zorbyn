from datetime import datetime, timezone

import numpy as np
from shapely.geometry import box

from zorbyn.domain.models import Asset, Observation
from zorbyn.pipeline.engine_watch import analyze_pair


def _obs(asset, day, source):
    return Observation(
        asset.asset_id,
        datetime(2026, 1, day, tzinfo=timezone.utc),
        source,
        geometry=asset.geometry,
        quality=1.0,
    )


def test_watch_produces_inspectable_event_and_evidence():
    asset = Asset("site", box(78.4, 17.3, 78.41, 17.31))
    before = _obs(asset, 1, "sentinel-2")
    after = _obs(asset, 20, "sentinel-2")
    a = np.zeros((20, 20))
    b = a.copy()
    b[5:10, 5:10] = 1
    analysis = analyze_pair(asset, before, after, a, b, threshold=.5, min_pixels=4)
    assert analysis.result.is_actionable
    assert analysis.event is not None
    assert analysis.evidence is not None
    assert analysis.signal is not None
    assert analysis.event.evidence_ids == (analysis.evidence.evidence_id,)


def test_watch_blocks_bad_raster_quality():
    asset = Asset("site", box(78.4, 17.3, 78.41, 17.31))
    before = _obs(asset, 1, "sentinel-2")
    after = _obs(asset, 20, "sentinel-2")
    a = np.full((10, 10), np.nan)
    b = np.zeros((10, 10))
    analysis = analyze_pair(asset, before, after, a, b)
    assert analysis.result.status == "blocked"
    assert not analysis.result.is_actionable


def test_watch_rejects_unaligned_shapes():
    asset = Asset("site", box(78.4, 17.3, 78.41, 17.31))
    before = _obs(asset, 1, "sentinel-2")
    after = _obs(asset, 20, "sentinel-2")
    try:
        analyze_pair(asset, before, after, np.zeros((4, 4)), np.zeros((5, 5)))
    except ValueError as exc:
        assert "identical shapes" in str(exc)
    else:
        raise AssertionError("shape mismatch must fail")
