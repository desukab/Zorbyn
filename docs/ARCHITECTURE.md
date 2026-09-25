# Zorbyn Architecture

## Core model
AREA/ASSET → OBSERVATION → SIGNAL → EVENT → EVIDENCE → BACKTEST

Zorbyn separates raw observations from derived intelligence.

## Layers
1. Acquisition — STAC/Sentinel, RERA, OSM and other public sources.
2. Geospatial processing — AOIs, grids, imagery normalization, temporal composites.
3. Signals — construction, developed-land change, infrastructure, accessibility, supply, market and risk.
4. Evidence — provenance, timestamps, source records and processing methods.
5. Evaluation — historical snapshots and leakage-safe backtests.
6. API/UI — inspectable map and research reports.

## Initial stack
Python, FastAPI, PostgreSQL/PostGIS, STAC clients, Rasterio/GDAL, GeoPandas/Shapely, Xarray/Dask where justified, MapLibre, Docker Compose.

Compute must remain portable between a developer laptop and an Azure worker.

## Design rule
Never turn weak proxies into an opaque investment score without exposing the underlying signals and validating them historically.
