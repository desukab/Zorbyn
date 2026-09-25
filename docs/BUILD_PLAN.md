# Zorbyn build plan

Zorbyn is a physical-reality intelligence platform, not a thin satellite dashboard.

## Engineering layers

1. Data contracts and provenance
2. STAC/Sentinel/Landsat ingestion
3. Raster quality, alignment and temporal normalization
4. Change detection and event extraction
5. Asset identity and asset passports
6. Foundation-model adapters
7. Roads, buildings, terrain, weather and public-record context
8. Reality Graph and evidence graph
9. Historical backtesting with strict cutoff dates
10. Research API, web application, jobs, observability and security

LOC is a scale reference, not a reason to add filler. The target is a large, testable engineering system with meaningful coverage.

TerraMind and Prithvi should be integrated behind adapters so model implementations remain replaceable. Model, dataset and map-data licenses must be audited before commercial distribution.
