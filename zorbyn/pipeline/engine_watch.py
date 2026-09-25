from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID

import numpy as np

from zorbyn.change.corroboration import assess
from zorbyn.change.metrics import robust_change
from zorbyn.change.spatial import clean_change
from zorbyn.change.stability import temporal_stability
from zorbyn.domain.models import Asset, Event, EventType, Evidence, Observation, Signal, SignalType
from zorbyn.evidence.chain import make_link
from zorbyn.evidence.confidence import combine_confidence
from zorbyn.observation.pairs import make_pair
from zorbyn.observation.quality import assess as assess_quality
from zorbyn.pipeline.result import PipelineResult


@dataclass(frozen=True)
class WatchAnalysis:
    result: PipelineResult
    signal: Signal | None
    event: Event | None
    evidence: Evidence | None
    evidence_link: object | None
    changed_mask: np.ndarray


def analyze_pair(
    asset: Asset,
    before: Observation,
    after: Observation,
    before_values,
    after_values,
    *,
    threshold: float = 0.1,
    min_pixels: int = 4,
    sensor_scores: dict[str, float] | None = None,
) -> WatchAnalysis:
    """Run the deterministic, inspectable Watch core on two aligned observations.

    This function deliberately refuses to invent evidence: invalid observations
    produce a blocked result rather than a fabricated event.
    """
    make_pair(before, after)
    a = np.asarray(before_values, dtype=float)
    b = np.asarray(after_values, dtype=float)
    if a.shape != b.shape:
        raise ValueError("before and after arrays must have identical shapes")
    if a.ndim != 2:
        raise ValueError("watch inputs must be 2D rasters")

    qa = assess_quality(a)
    qb = assess_quality(b)
    if not qa.acceptable or not qb.acceptable:
        warnings = []
        if not qa.acceptable:
            warnings.append("before_observation_quality_below_gate")
        if not qb.acceptable:
            warnings.append("after_observation_quality_below_gate")
        result = PipelineResult("blocked", 2, int(qa.acceptable) + int(qb.acceptable), 0, 0, tuple(warnings))
        return WatchAnalysis(result, None, None, None, None, np.zeros_like(a, dtype=bool))

    metrics = robust_change(a, b, threshold)
    raw_mask = np.isfinite(a) & np.isfinite(b) & (np.abs(b - a) >= threshold)
    spatial = clean_change(raw_mask, min_pixels=min_pixels)
    stability_ratio, support, stable = temporal_stability(
        np.stack([raw_mask.astype(float), spatial.mask.astype(float)]),
        threshold=0.5,
        min_support=2,
    )
    corroboration = assess(sensor_scores or {"optical": min(1.0, metrics.changed_fraction * 2.0)})
    detector_confidence = min(1.0, metrics.changed_fraction * 2.0)
    confidence = combine_confidence(
        min(before.quality, after.quality),
        detector_confidence,
        corroboration.agreement,
        correlation_penalty=0.15 if corroboration.conflict else 0.0,
    )

    if spatial.objects == 0 or not bool(np.any(stable)):
        result = PipelineResult(
            "complete", 2, 2, 0, 0,
            ("no_stable_spatial_change",) if spatial.objects == 0 else ("change_not_temporally_stable",),
            {"changed_fraction": metrics.changed_fraction, "objects": spatial.objects},
        )
        return WatchAnalysis(result, None, None, None, None, spatial.mask)

    signal = Signal(
        asset.asset_id,
        SignalType.CONSTRUCTION,
        after.observed_at,
        metrics.changed_fraction,
        confidence,
        "deterministic_spatial_temporal_v1",
        {"objects": spatial.objects, "elapsed_days": make_pair(before, after).elapsed_days},
    )
    evidence = Evidence(
        asset.asset_id,
        after.source,
        after.observed_at,
        after.item_id or after.source,
        "Aligned observation pair contains spatially cleaned and temporally stable change.",
        confidence,
        after.geometry,
        {"before": str(before.observation_id), "after": str(after.observation_id)},
    )
    link = make_link(
        str(evidence.evidence_id),
        "Observed physical change supported by raster comparison and temporal stability.",
        (str(before.observation_id), str(after.observation_id)),
        confidence,
    )
    event = Event(
        asset.asset_id,
        EventType.CONSTRUCTION_PROGRESS,
        before.observed_at,
        after.observed_at,
        confidence,
        (signal.signal_id,),
        (evidence.evidence_id,),
        {"corroboration": corroboration.reason, "stable_pixels": int(stable.sum())},
    )
    result = PipelineResult(
        "complete", 2, 2, 1, 1, (),
        {"changed_fraction": metrics.changed_fraction, "confidence": confidence, "objects": spatial.objects},
    )
    return WatchAnalysis(result, signal, event, evidence, link, spatial.mask)
